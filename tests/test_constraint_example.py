"""Example: constraints of Pagila rental (feature example, AC-1). Data layer: transaction (rolled back by the fixture)."""
import psycopg
import pytest

pytestmark = pytest.mark.feature("example")

INSERT = ("insert into public.rental(rental_date, inventory_id, customer_id, staff_id) "
          "values (%s, %s, %s, %s) returning rental_id")


@pytest.mark.tc("TC-001")
def test_rental_needs_an_existing_inventory(pagila):
    missing = pagila.execute("select coalesce(max(inventory_id), 0) + 1 from public.inventory").fetchone()[0]
    # The savepoint keeps the outer transaction usable after the expected error (23503)
    with pytest.raises(psycopg.errors.ForeignKeyViolation):
        with pagila.transaction():
            pagila.execute(INSERT, ("2026-01-01 10:00", missing, 1, 1))
    # control: the same insert with an existing inventory is accepted
    assert pagila.execute(INSERT, ("2026-01-01 10:00", 1, 1, 1)).fetchone()[0] > 0


@pytest.mark.tc("TC-002")
def test_same_rental_cannot_be_recorded_twice(pagila):
    pagila.execute(INSERT, ("2026-01-02 10:00", 2, 1, 1))
    with pytest.raises(psycopg.errors.UniqueViolation):
        with pagila.transaction():
            pagila.execute(INSERT, ("2026-01-02 10:00", 2, 1, 1))
    # control: one second later is another rental
    pagila.execute(INSERT, ("2026-01-02 10:00:01", 2, 1, 1))
