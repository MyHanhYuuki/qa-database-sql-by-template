"""Rules of the rental table and of the rent-and-pay transaction (feature pagila-rental-payment, AC-3, AC-9, AC-10).

Data layer: transaction (outer transaction of the fixture, rolled back after each test). An operation expected to fail
runs inside a savepoint (pagila.transaction()), and every refused operation is followed by a read of the tables it
touched, compared with the state before (DB-04, DB-05)."""
import psycopg
import pytest

pytestmark = pytest.mark.feature("pagila-rental-payment")

FREE_COPY = """
    select i.inventory_id from public.inventory i
    where not exists (select 1 from public.rental r where r.inventory_id = i.inventory_id and r.return_date is null)
    order by 1 limit 1
    """
OPEN_COPY = "select inventory_id from public.rental where return_date is null order by inventory_id limit 1"
TWO_CUSTOMERS = "select customer_id from public.customer order by customer_id limit 2"
STAFF = "select min(staff_id) from public.staff"
RENT = ("insert into public.rental(rental_date, inventory_id, customer_id, staff_id) "
        "values (now(), %s, %s, %s) returning rental_id")
OPEN_COUNT = "select count(*) from public.rental where inventory_id = %s and return_date is null"


def one(conn, query, params=None):
    return conn.execute(query, params).fetchone()[0]


@pytest.mark.tc("TC-005")
def test_second_open_rental_on_the_same_copy_is_refused(pagila):
    copy = one(pagila, FREE_COPY)
    (a,), (b,) = pagila.execute(TWO_CUSTOMERS).fetchall()
    staff = one(pagila, STAFF)
    pagila.execute(RENT, (copy, a, staff))
    assert one(pagila, OPEN_COUNT, (copy,)) == 1
    second, refused = None, None
    try:
        with pagila.transaction():
            second = one(pagila, RENT, (copy, b, staff))
    except psycopg.errors.IntegrityError as e:
        refused = e.sqlstate
    open_now = one(pagila, OPEN_COUNT, (copy,))
    assert refused is not None and open_now == 1, (
        f"CSDL nhận lượt thuê mở thứ hai (rental_id {second}) trên bản đĩa {copy}: {open_now} lượt mở")


# Temporary repair for the negative control (casebook.md INV-01): the later rental of every overlapping pair moves to a
# new copy of the same film and store, so no pair is left. The repair is written here by the test; the violation query
# itself is only run by neg from casebook.md.
LATER_OF_PAIR = """
    select distinct b.rental_id, i.film_id, i.store_id
    from public.rental a
    join public.rental b on b.inventory_id = a.inventory_id and b.rental_id > a.rental_id
    join public.inventory i on i.inventory_id = b.inventory_id
    where a.rental_date < coalesce(b.return_date, 'infinity'::timestamptz)
      and b.rental_date < coalesce(a.return_date, 'infinity'::timestamptz)
    """
NEW_COPY_OF = "insert into public.inventory(film_id, store_id) values (%s, %s) returning inventory_id"
BREAK_OPEN = "insert into public.rental(rental_date, inventory_id, customer_id, staff_id) values (now(), %s, %s, %s)"


@pytest.mark.tc("TC-006")
@pytest.mark.invariant("INV-01")
def test_rentals_of_a_copy_do_not_overlap(pagila, neg):
    customer, staff = one(pagila, TWO_CUSTOMERS), one(pagila, STAFF)
    film, store = pagila.execute("select film_id, store_id from public.inventory order by inventory_id limit 1").fetchone()
    with pagila.transaction():  # savepoint: repaired data, rolled back below
        for rental, f, s in pagila.execute(LATER_OF_PAIR).fetchall():
            pagila.execute("update public.rental set inventory_id = %s where rental_id = %s",
                           (one(pagila, NEW_COPY_OF, (f, s)), rental))
        # half-open interval (Q1): return and next rental at the same instant on one copy is not an overlap
        edge = one(pagila, NEW_COPY_OF, (film, store))
        pagila.execute("insert into public.rental(rental_date, inventory_id, customer_id, staff_id, return_date) "
                       "values (timestamptz '2026-01-10 10:00+00', %s, %s, %s, timestamptz '2026-01-12 10:00+00')",
                       (edge, customer, staff))
        pagila.execute("insert into public.rental(rental_date, inventory_id, customer_id, staff_id) "
                       "values (timestamptz '2026-01-12 10:00+00', %s, %s, %s)", (edge, customer, staff))
        copy = one(pagila, OPEN_COPY)
        rows = neg(pagila, "INV-01", BREAK_OPEN, (copy, customer, staff))
        assert {r[2] for r in rows} == {copy}
        raise psycopg.Rollback()
    # the check itself, on the data of the run (snapshot DS-01 as loaded)
    neg(pagila, "INV-01", BREAK_OPEN, (one(pagila, OPEN_COPY), customer, staff))


RENTAL_COUNT = "select count(*) from public.rental"
PAYMENT_COUNT = "select count(*) from public.payment"
PAY = ("insert into public.payment(customer_id, staff_id, rental_id, amount, payment_date) "
       "values (%s, %s, %s, %s, now()) returning payment_id")


@pytest.mark.tc("TC-020")
def test_rent_and_pay_failing_at_payment_keeps_nothing(pagila):
    copy = one(pagila, FREE_COPY)
    (customer,), _ = pagila.execute(TWO_CUSTOMERS).fetchall()
    staff = one(pagila, STAFF)
    before = (one(pagila, RENTAL_COUNT), one(pagila, PAYMENT_COUNT), one(pagila, OPEN_COUNT, (copy,)))
    with pytest.raises(psycopg.errors.NumericValueOutOfRange):  # 22003: 1000.00 does not fit numeric(5,2)
        with pagila.transaction():
            rental = one(pagila, RENT, (copy, customer, staff))
            pagila.execute(PAY, (customer, staff, rental, 1000.00))
    after = (one(pagila, RENTAL_COUNT), one(pagila, PAYMENT_COUNT), one(pagila, OPEN_COUNT, (copy,)))
    assert after == before == (before[0], before[1], 0)


@pytest.mark.tc("TC-021")
@pytest.mark.parametrize("statement", [
    "truncate public.rental",
    "truncate public.payment",
    "alter table public.rental add column qa_probe int",
    "alter table public.payment add column qa_probe int",
])
def test_application_role_cannot_truncate_or_alter(pagila, statement):
    before = (one(pagila, RENTAL_COUNT), one(pagila, PAYMENT_COUNT))
    with pytest.raises(psycopg.errors.InsufficientPrivilege):  # 42501
        with pagila.transaction():
            pagila.execute(statement)
    assert (one(pagila, RENTAL_COUNT), one(pagila, PAYMENT_COUNT)) == before
