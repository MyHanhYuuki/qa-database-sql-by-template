"""Payments: partitions, amounts, references and reconciliation (feature pagila-rental-payment, AC-5 → AC-8).

Data layer: transaction. Each value of a boundary or partition test runs in its own savepoint and every case is read
back (count of payment) before the next one, so a refused insert is proven to leave nothing (DB-04). The test collects
every case and asserts once, so one run shows all the deviations of the table.
The violation queries of INV-02 → INV-05 are read from casebook.md by the neg fixture; the test only gives the mutation."""
import datetime as dt
from decimal import Decimal

import psycopg
import pytest

pytestmark = pytest.mark.feature("pagila-rental-payment")

UTC = dt.timezone.utc
RENTAL = "select rental_id, customer_id, staff_id from public.rental order by rental_id limit 1"
PAY = ("insert into public.payment(customer_id, staff_id, rental_id, amount, payment_date) "
       "values (%s, %s, %s, %s, %s) returning tableoid::regclass::text, payment_id, amount")
PAY_NOW = ("insert into public.payment(customer_id, staff_id, rental_id, amount, payment_date) "
           "values (%s, %s, %s, %s, now()) returning tableoid::regclass::text, payment_id, amount")
PAYMENT_COUNT = "select count(*) from public.payment"
INSERT_PAYMENT = ("insert into public.payment(customer_id, staff_id, rental_id, amount, payment_date) "
                  "values (%s, %s, %s, %s, %s)")


def try_pay(conn, query, params):
    """(stored row or None, SQLSTATE or None, payments added): the insert in a savepoint, then a read back."""
    before = conn.execute(PAYMENT_COUNT).fetchone()[0]
    row, state = None, None
    try:
        with conn.transaction():
            row = conn.execute(query, params).fetchone()
    except psycopg.Error as e:
        state = e.sqlstate
    return row, state, conn.execute(PAYMENT_COUNT).fetchone()[0] - before


@pytest.mark.tc("TC-012")
def test_payment_goes_to_the_partition_of_its_utc_month(pagila):
    rental, customer, staff = pagila.execute(RENTAL).fetchone()
    got = []
    for when in (dt.datetime(2026, 1, 15, 10, 0, tzinfo=UTC), dt.datetime(2026, 1, 31, 23, 59, 59, tzinfo=UTC)):
        part, pid, _ = pagila.execute(PAY, (customer, staff, rental, Decimal("1.00"), when)).fetchone()
        seen = pagila.execute("select count(*) from public.payment where payment_id = %s and payment_date = %s",
                              (pid, when)).fetchone()[0]
        got.append((part, seen))
    assert got == [("payment_p2026_01", 1), ("payment_p2026_01", 1)]


@pytest.mark.tc("TC-013")
def test_payment_date_boundaries(pagila):
    rental, customer, staff = pagila.execute(RENTAL).fetchone()
    cases = {  # value -> accepted? (AC-5, Q11): from the opening day 2022-01-01 UTC up to the current day
        "2021-12-31 23:59:59.999999+00": False,
        "2022-01-01 00:00:00+00": True,
        "2026-07-31 23:59:59.999999+00": True,
        "2026-08-01 00:00:00+00": True,
    }
    deviations = {}
    for value, accept in cases.items():
        row, state, added = try_pay(pagila, PAY, (customer, staff, rental, Decimal("1.00"), value))
        if (row is not None) != accept or added != (1 if accept else 0):
            deviations[value] = {"mong đợi": "ghi được" if accept else "từ chối", "SQLSTATE": state, "thêm": added}
    row, state, added = try_pay(pagila, PAY_NOW, (customer, staff, rental, Decimal("1.00")))
    if row is None or added != 1:
        deviations["now()"] = {"mong đợi": "ghi được", "SQLSTATE": state, "thêm": added}
    assert deviations == {}


@pytest.mark.tc("TC-014")
def test_payment_amount_boundaries_and_rounding(pagila):
    rental, customer, staff = pagila.execute(RENTAL).fetchone()
    when = dt.datetime(2026, 1, 15, 10, 0, tzinfo=UTC)
    cases = {  # value -> stored amount, or None when refused (AC-6, Q8, Q9)
        "-0.01": None,
        "0.00": Decimal("0.00"),
        "999.99": Decimal("999.99"),
        "1000.00": None,
        "1.005": Decimal("1.01"),
        "999.995": None,  # rounds to 1000.00: does not fit
        "-0.004": Decimal("0.00"),  # rounds to 0.00, not negative
    }
    overflow = {"1000.00", "999.995"}  # refused by the type itself: 22003
    deviations = {}
    for value, want in cases.items():
        row, state, added = try_pay(pagila, PAY, (customer, staff, rental, Decimal(value), when))
        stored = row[2] if row else None
        if stored != want or added != (0 if want is None else 1) or (value in overflow and state != "22003"):
            deviations[value] = {"mong đợi": "từ chối" if want is None else str(want),
                                 "lưu": None if stored is None else str(stored), "SQLSTATE": state, "thêm": added}
    assert deviations == {}


@pytest.mark.tc("TC-015")
def test_orphan_payment_is_refused_in_every_partition(pagila):
    rental, customer, staff = pagila.execute(RENTAL).fetchone()
    no_rental = pagila.execute("select max(rental_id) + 1000 from public.rental").fetchone()[0]
    no_customer = pagila.execute("select max(customer_id) + 1000 from public.customer").fetchone()[0]
    no_staff = pagila.execute("select max(staff_id) + 1000 from public.staff").fetchone()[0]
    with_fk = dt.datetime(2022, 3, 15, 10, 0, tzinfo=UTC)     # partition payment_p2022_03 has foreign keys
    without_fk = dt.datetime(2026, 1, 15, 10, 0, tzinfo=UTC)  # partition payment_p2026_01 has none (O-10)
    cases = {
        "lượt thuê không có, 2022-03": (customer, staff, no_rental, Decimal("1.00"), with_fk),
        "lượt thuê không có, 2026-01": (customer, staff, no_rental, Decimal("1.00"), without_fk),
        "khách không có, 2026-01": (no_customer, staff, rental, Decimal("1.00"), without_fk),
        "nhân viên không có, 2026-01": (customer, no_staff, rental, Decimal("1.00"), without_fk),
    }
    deviations = {}
    for name, params in cases.items():
        row, state, added = try_pay(pagila, PAY, params)
        if state != "23503" or added != 0:
            deviations[name] = {"mong đợi": "23503", "SQLSTATE": state, "thêm": added,
                                "phân vùng": row[0] if row else None}
    assert deviations == {}


@pytest.mark.tc("TC-016")
@pytest.mark.invariant("INV-02")
def test_no_orphan_payment_in_the_data(pagila, neg):
    _, customer, staff = pagila.execute(RENTAL).fetchone()
    no_rental = pagila.execute("select max(rental_id) + 1000 from public.rental").fetchone()[0]
    when = dt.datetime(2026, 1, 15, 10, 0, tzinfo=UTC)
    rental = pagila.execute(RENTAL).fetchone()[0]
    no_customer = pagila.execute("select max(customer_id) + 1000 from public.customer").fetchone()[0]
    no_staff = pagila.execute("select max(staff_id) + 1000 from public.staff").fetchone()[0]
    rows = neg(pagila, "INV-02", INSERT_PAYMENT, (customer, staff, no_rental, Decimal("1.00"), when))
    assert [r[1] for r in rows] == [when]
    rows = neg(pagila, "INV-02", INSERT_PAYMENT, (no_customer, staff, rental, Decimal("1.00"), when))
    assert [r[1] for r in rows] == [when]
    rows = neg(pagila, "INV-02", INSERT_PAYMENT, (customer, no_staff, rental, Decimal("1.00"), when))
    assert [r[1] for r in rows] == [when]


BREAK_CUSTOMER = "update public.payment set customer_id = %s where payment_id = %s and payment_date = %s"
BREAK_DATE = ("update public.payment p set payment_date = r.rental_date - interval '1 day' from public.rental r "
              "where r.rental_id = p.rental_id and p.payment_id = %s and p.payment_date = %s")


@pytest.mark.tc("TC-017")
@pytest.mark.invariant("INV-03")
def test_payment_customer_is_the_rental_customer(pagila, neg):
    pid, pdate, customer = pagila.execute(
        "select payment_id, payment_date, customer_id from public.payment order by payment_date, payment_id limit 1"
    ).fetchone()
    other = pagila.execute("select min(customer_id) from public.customer where customer_id <> %s", (customer,)).fetchone()[0]
    with pagila.transaction():  # savepoint: payments given the customer of their rental (temporary repair)
        pagila.execute("update public.payment p set customer_id = r.customer_id from public.rental r "
                       "where r.rental_id = p.rental_id and p.customer_id <> r.customer_id")
        rows = neg(pagila, "INV-03", BREAK_CUSTOMER, (other, pid, pdate))
        assert [r[0] for r in rows] == [pid]
        raise psycopg.Rollback()
    neg(pagila, "INV-03", BREAK_CUSTOMER, (other, pid, pdate))  # the check on the data of the run


@pytest.mark.tc("TC-018")
@pytest.mark.invariant("INV-04")
def test_payment_is_not_before_the_rental(pagila, neg):
    pid, pdate = pagila.execute(
        "select p.payment_id, p.payment_date from public.payment p join public.rental r on r.rental_id = p.rental_id "
        "where p.payment_date >= r.rental_date order by p.payment_date, p.payment_id limit 1").fetchone()
    with pagila.transaction():  # savepoint: early payments moved to the rental date (temporary repair)
        pagila.execute("update public.payment p set payment_date = r.rental_date from public.rental r "
                       "where r.rental_id = p.rental_id and p.payment_date < r.rental_date")
        rows = neg(pagila, "INV-04", BREAK_DATE, (pid, pdate))
        assert [r[0] for r in rows] == [pid]
        raise psycopg.Rollback()
    neg(pagila, "INV-04", BREAK_DATE, (pid, pdate))  # the check on the data of the run


@pytest.mark.tc("TC-019")
@pytest.mark.invariant("INV-05")
def test_no_negative_payment_in_the_data(pagila, neg):
    rental, customer, staff = pagila.execute(RENTAL).fetchone()
    when = dt.datetime(2026, 1, 15, 10, 0, tzinfo=UTC)
    rows = neg(pagila, "INV-05",
               "insert into public.payment(customer_id, staff_id, rental_id, amount, payment_date) "
               "values (%s, %s, %s, %s, %s)", (customer, staff, rental, Decimal("-0.01"), when))
    assert [(r[1], r[2]) for r in rows] == [(when, Decimal("-0.01"))]
