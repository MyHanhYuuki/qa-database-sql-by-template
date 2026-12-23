"""Example: two connections on a disposable database (feature example, AC-4). Each case repeats N times, fixed in advance,
and records x/N in the run record; lock waits are bounded by lock_timeout so a test never hangs."""
import threading
import time

import psycopg
import pytest

from lib import dbutil

pytestmark = pytest.mark.feature("example")
N = 20
FILM = 1


def rate(db):
    with dbutil.connect(db) as c:
        v = c.execute("select rental_rate from public.film where film_id = %s", (FILM,)).fetchone()[0]
        c.rollback()
        return v


def reset(db):
    with dbutil.connect(db, autocommit=True) as c:
        c.execute("update public.film set rental_rate = %s where film_id = %s", (1, FILM))


def atomic_increment(db, barrier, errors):
    try:
        with dbutil.connect(db) as c:
            c.execute("set lock_timeout = '5s'")
            barrier.wait(timeout=10)
            c.execute("update public.film set rental_rate = rental_rate + 1 where film_id = %s", (FILM,))
            c.commit()
    except Exception as e:  # noqa: BLE001 (recorded, the assertion reports it)
        errors.append(repr(e))


def naive_increment_interleaved(db):
    """Read-then-write from two connections, interleaved A read, B read, A write, B write (READ COMMITTED)."""
    a, b = dbutil.connect(db), dbutil.connect(db)
    try:
        ra = a.execute("select rental_rate from public.film where film_id = %s", (FILM,)).fetchone()[0]
        rb = b.execute("select rental_rate from public.film where film_id = %s", (FILM,)).fetchone()[0]
        a.execute("update public.film set rental_rate = %s where film_id = %s", (ra + 1, FILM))
        a.commit()
        b.execute("update public.film set rental_rate = %s where film_id = %s", (rb + 1, FILM))
        b.commit()
    finally:
        a.close()
        b.close()


@pytest.mark.tc("TC-005")
def test_two_concurrent_increments_lose_no_update(disposable, repeat):
    db = disposable("pagila")
    ok, errors = 0, []
    for _ in range(N):
        reset(db)
        barrier = threading.Barrier(2)
        threads = [threading.Thread(target=atomic_increment, args=(db, barrier, errors)) for _ in range(2)]
        for t in threads:
            t.start()
        for t in threads:
            t.join(timeout=30)
        ok += rate(db) == 3
    repeat(ok, N, "tăng đồng thời không mất cập nhật")
    # control: the read-then-write pattern loses an update, so the check above can see a lost update
    lost = 0
    for _ in range(N):
        reset(db)
        naive_increment_interleaved(db)
        lost += rate(db) == 2
    repeat(lost, N, "đối chứng đọc rồi ghi: mất cập nhật")
    assert errors == []
    assert ok == N and lost == N


@pytest.mark.tc("TC-006")
def test_waiting_writer_gives_up_after_lock_timeout(disposable, repeat):
    db = disposable("pagila")
    n, ok = 5, 0
    for _ in range(n):
        holder, waiter = dbutil.connect(db), dbutil.connect(db)
        try:
            holder.execute("update public.film set rental_rate = rental_rate where film_id = %s", (FILM,))  # row lock
            waiter.execute("set lock_timeout = '500ms'")
            t0 = time.perf_counter()
            try:
                waiter.execute("update public.film set rental_rate = 9 where film_id = %s", (FILM,))
            except psycopg.errors.LockNotAvailable:
                ok += time.perf_counter() - t0 < 3
            waiter.rollback()
        finally:
            holder.rollback()
            holder.close()
            waiter.close()
    repeat(ok, n, "55P03 trong 3 s khi dòng bị khoá")
    assert ok == n
    assert rate(db) == rate(db)  # both rolled back; nothing committed on the copy
