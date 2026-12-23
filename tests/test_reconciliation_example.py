"""Example: reconciliation queries with a negative control, and a function checked against an independent oracle.

INV-01 (casebook.md): the total of an invoice equals the sum of unit_price x quantity of its lines. Every quantity of
Chinook is 1, so a wrong query that forgets quantity also returns 0 rows on the original data: the negative control
sets a quantity to 2 to prove the query sees quantity.

The violation query is not written here: the neg fixture reads it from the ```sql block of INV-01 in casebook.md and runs
it on the data (0 rows), on the broken data (the invoice of the changed line) and after the rollback (0 rows)."""
import pytest

pytestmark = pytest.mark.feature("example")


@pytest.mark.tc("TC-003")
@pytest.mark.invariant("INV-01")
def test_invoice_total_equals_its_lines(chinook, neg):
    line_id, invoice_id = chinook.execute(
        "select invoice_line_id, invoice_id from public.invoice_line where quantity = %s order by invoice_line_id limit 1",
        (1,)).fetchone()
    rows = neg(chinook, "INV-01", "update public.invoice_line set quantity = %s where invoice_line_id = %s", (2, line_id))
    assert [r[0] for r in rows] == [invoice_id]


@pytest.mark.tc("TC-004")
@pytest.mark.sut("public.film_in_stock")
def test_film_in_stock_matches_an_independent_query(pagila, q):
    got = q.sut(pagila, "select * from public.film_in_stock(%s, %s)", (1, 1))
    # Oracle from the requirement (AC-3), not from the function body: copies of the film in the store with no open rental
    want = q.oracle(pagila, """
        select i.inventory_id from public.inventory i
        where i.film_id = %s and i.store_id = %s
          and not exists (select 1 from public.rental r where r.inventory_id = i.inventory_id and r.return_date is null)
        """, (1, 1))
    assert sorted(got) == sorted(want) and got
    # control on the same data: rent one copy out, it leaves the result of both sides
    rented = want[0][0]
    pagila.execute("insert into public.rental(rental_date, inventory_id, customer_id, staff_id) values (now(), %s, %s, %s)",
                   (rented, 1, 1))
    assert (rented,) not in q.sut(pagila, "select * from public.film_in_stock(%s, %s)", (1, 1))
