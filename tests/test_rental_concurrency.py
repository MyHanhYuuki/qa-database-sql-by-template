"""Two sessions on the same copy or rental (feature pagila-rental-payment, AC-3, Q17). Data layer: disposable.

Every case runs N = 20 times, fixed in advance (data-plan.md section 2), on one disposable database, each repetition on
another free copy; x/N goes to the run record through the repeat fixture, and the test asserts x == N (no retry, no
flaky label: DB-06, C-49). The order of the operations of the two sessions is fixed by the test, not by timing, except
in TC-009 where session B must wait for the row lock of A (a thread, bounded by lock_timeout). Each session sets
lock_timeout so a test never hangs."""
import threading
import time

import psycopg
import pytest

from lib import dbutil

pytestmark = pytest.mark.feature("pagila-rental-payment")
N = 20
ACCEPTED_REFUSALS = {"23505", "23P01", "40001"}  # Q17: unique, exclusion, serialization failure

FREE_COPIES = """
    select i.inventory_id from public.inventory i
    where not exists (select 1 from public.rental r where r.inventory_id = i.inventory_id and r.return_date is null)
    order by 1 limit %s
    """
TWO_CUSTOMERS = "select customer_id from public.customer order by customer_id limit 2"
RENT = ("insert into public.rental(rental_date, inventory_id, customer_id, staff_id) "
        "values (now(), %s, %s, %s) returning rental_id")
OPEN_COUNT = "select count(*) from public.rental where inventory_id = %s and return_date is null"


def setup(db, n):
    with dbutil.connect(db) as c:
        copies = [r[0] for r in c.execute(FREE_COPIES, (n,)).fetchall()]
        a, b = [r[0] for r in c.execute(TWO_CUSTOMERS).fetchall()]
        staff = c.execute("select min(staff_id) from public.staff").fetchone()[0]
        c.rollback()
    assert len(copies) == n
    return copies, a, b, staff


def session(db, isolation=None):
    c = dbutil.connect(db)
    c.execute("set lock_timeout = '5s'")
    c.execute("set statement_timeout = '15s'")
    c.commit()
    if isolation is not None:
        c.isolation_level = isolation
    return c


def open_count(db, copy):
    with dbutil.connect(db) as c:
        n = c.execute(OPEN_COUNT, (copy,)).fetchone()[0]
        c.rollback()
        return n


def check_then_rent(db, copy, a, b, staff, isolation, check_sql, check_ok):
    """A checks, B checks, A rents and commits, B rents and commits. Returns (A error, B error, open rentals)."""
    sa, sb = session(db, isolation), session(db, isolation)
    errors = [None, None]
    try:
        assert check_ok(sa.execute(check_sql, (copy,)).fetchone()[0])
        assert check_ok(sb.execute(check_sql, (copy,)).fetchone()[0])
        for i, (s, customer) in enumerate(((sa, a), (sb, b))):
            try:
                s.execute(RENT, (copy, customer, staff))
                s.commit()
            except psycopg.Error as e:
                errors[i] = e.sqlstate
                s.rollback()
    finally:
        sa.close()
        sb.close()
    return errors[0], errors[1], open_count(db, copy)


@pytest.mark.tc("TC-007")
def test_check_then_rent_read_committed_gives_one_open_rental(disposable, repeat):
    db = disposable("pagila")
    copies, a, b, staff = setup(db, N)
    ok, seen = 0, []
    for copy in copies:
        try:
            ea, eb, n_open = check_then_rent(db, copy, a, b, staff, psycopg.IsolationLevel.READ_COMMITTED,
                                             "select public.inventory_in_stock(%s)", lambda v: v is True)
        except (psycopg.Error, AssertionError) as e:  # counted as a failed repetition, x/N still recorded
            ea, eb, n_open = repr(e), None, None
        good = ea is None and eb in ACCEPTED_REFUSALS and n_open == 1
        ok += good
        if not good:
            seen.append((copy, ea, eb, n_open))
    repeat(ok, N, "READ COMMITTED: đúng một lượt thuê mở khi hai phiên kiểm rồi thuê")
    assert ok == N, f"{N - ok}/{N} lần sai; vài lần đầu (bản đĩa, lỗi A, lỗi B, số lượt mở): {seen[:3]}"


@pytest.mark.tc("TC-008")
def test_check_then_rent_serializable_refuses_the_second(disposable, repeat):
    db = disposable("pagila")
    copies, a, b, staff = setup(db, N)
    ok, seen = 0, []
    for copy in copies:
        try:
            ea, eb, n_open = check_then_rent(db, copy, a, b, staff, psycopg.IsolationLevel.SERIALIZABLE,
                                             OPEN_COUNT, lambda v: v == 0)
        except (psycopg.Error, AssertionError) as e:  # counted as a failed repetition, x/N still recorded
            ea, eb, n_open = repr(e), None, None
        good = ea is None and eb in ACCEPTED_REFUSALS and n_open == 1
        ok += good
        if not good:
            seen.append((copy, ea, eb, n_open))
    repeat(ok, N, "SERIALIZABLE: phiên sau bị từ chối, đúng một lượt thuê mở")
    assert ok == N, f"{N - ok}/{N} lần sai; vài lần đầu (bản đĩa, lỗi A, lỗi B, số lượt mở): {seen[:3]}"


RETURN = "update public.rental set return_date = %s where rental_id = %s and return_date is null"
WAITING = ("select count(*) from pg_stat_activity where datname = current_database() "
           "and wait_event_type = 'Lock' and query like %s")


def wait_until_blocked(db, timeout=5.0):
    deadline = time.monotonic() + timeout
    with dbutil.connect(db, autocommit=True) as c:
        while time.monotonic() < deadline:
            if c.execute(WAITING, ("update public.rental set return_date%",)).fetchone()[0] >= 1:
                return True
            time.sleep(0.02)
    return False


@pytest.mark.tc("TC-009")
def test_two_sessions_return_the_same_rental_once(disposable, repeat):
    db = disposable("pagila")
    copies, a, _, staff = setup(db, N)
    ok, seen = 0, []
    for copy in copies:
        with dbutil.connect(db) as c:
            rental = c.execute(RENT, (copy, a, staff)).fetchone()[0]
            c.commit()
        sa, sb = session(db), session(db)
        res = {}
        try:
            ta, tb = sa.execute("select now() + interval '1 hour', now() + interval '2 hours'").fetchone()
            res["A"] = sa.execute(RETURN, (ta, rental)).rowcount

            def run_b():
                try:
                    res["B"] = sb.execute(RETURN, (tb, rental)).rowcount
                    sb.commit()
                except psycopg.Error as e:
                    res["B"] = e.sqlstate
                    sb.rollback()

            t = threading.Thread(target=run_b)
            t.start()
            blocked = wait_until_blocked(db)
            sa.commit()
            t.join(timeout=10)
        finally:
            sa.close()
            sb.close()
        with dbutil.connect(db) as c:
            final = c.execute("select return_date from public.rental where rental_id = %s", (rental,)).fetchone()[0]
            c.rollback()
        good = blocked and res.get("A") == 1 and res.get("B") == 0 and final == ta
        ok += good
        if not good:
            seen.append((rental, blocked, res, final == ta))
    repeat(ok, N, "hai phiên trả cùng lượt thuê: đúng một phiên ghi")
    assert ok == N, f"{N - ok}/{N} lần sai; vài lần đầu: {seen[:3]}"
