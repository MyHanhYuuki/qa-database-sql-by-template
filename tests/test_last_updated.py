"""Trigger last_updated on rental and inventory (feature pagila-rental-payment, AC-4, Q15).

Decision table of TC-010 (one rental row per rule, so a rule never sees the effect of another):

| Rule | Statement | last_update after |
|---|---|---|
| R1 | UPDATE of another column | time of the transaction |
| R2 | UPDATE that writes an old last_update itself | time of the transaction |
| R3 | UPDATE that changes nothing | time of the transaction |
| R4 | INSERT with an old last_update | the value given |
| R5 | INSERT without last_update | time of the transaction (column default) |
| R6 | UPDATE that matches no row | no row changes (last_update of the other rows untouched) |
| R7 | UPDATE of several rows in one statement | time of the transaction on each of them |

Oracle: the time of the transaction of the test, read with transaction_timestamp() in the same transaction (the
trigger uses CURRENT_TIMESTAMP, the start of the transaction). Data layer: transaction."""
import datetime as dt

import pytest

pytestmark = pytest.mark.feature("pagila-rental-payment")

OLD = dt.datetime(2000, 1, 1, tzinfo=dt.timezone.utc)
FIVE_RETURNED = "select rental_id from public.rental where return_date is not null order by rental_id limit 5"
LAST_UPDATE = "select last_update from public.rental where rental_id = %s"
FREE_COPY = """
    select i.inventory_id from public.inventory i
    where not exists (select 1 from public.rental r where r.inventory_id = i.inventory_id and r.return_date is null)
    order by 1 limit 1
    """


@pytest.mark.tc("TC-010")
def test_rental_last_update_decision_table(pagila):
    tx_time = pagila.execute("select transaction_timestamp()").fetchone()[0]
    r1, r2, r3, r7a, r7b = [r[0] for r in pagila.execute(FIVE_RETURNED).fetchall()]
    before = {r: pagila.execute(LAST_UPDATE, (r,)).fetchone()[0] for r in (r1, r2, r3, r7a, r7b)}
    assert all(v != tx_time for v in before.values())
    old_total = pagila.execute("select count(*) from public.rental where last_update = %s", (tx_time,)).fetchone()[0]
    no_row = pagila.execute("select max(rental_id) + 1000 from public.rental").fetchone()[0]
    assert pagila.execute("update public.rental set staff_id = staff_id where rental_id = %s", (no_row,)).rowcount == 0
    assert pagila.execute("select count(*) from public.rental where last_update = %s",
                          (tx_time,)).fetchone()[0] == old_total == 0  # R6
    assert pagila.execute("update public.rental set staff_id = staff_id where rental_id in (%s, %s)",
                          (r7a, r7b)).rowcount == 2
    pagila.execute("update public.rental set return_date = return_date + interval '1 second' where rental_id = %s", (r1,))
    pagila.execute("update public.rental set last_update = %s where rental_id = %s", (OLD, r2))
    pagila.execute("update public.rental set rental_id = rental_id where rental_id = %s", (r3,))
    copy = pagila.execute(FREE_COPY).fetchone()[0]
    customer, staff = pagila.execute("select min(customer_id), min(staff_id) from public.customer, public.staff").fetchone()
    r4 = pagila.execute("insert into public.rental(rental_date, inventory_id, customer_id, staff_id, return_date, last_update) "
                        "values (now(), %s, %s, %s, now(), %s) returning rental_id", (copy, customer, staff, OLD)).fetchone()[0]
    r5 = pagila.execute("insert into public.rental(rental_date, inventory_id, customer_id, staff_id, return_date) "
                        "values (now() + interval '1 second', %s, %s, %s, now() + interval '1 second') returning rental_id",
                        (copy, customer, staff)).fetchone()[0]
    got = {name: pagila.execute(LAST_UPDATE, (rid,)).fetchone()[0]
           for name, rid in (("R1", r1), ("R2", r2), ("R3", r3), ("R4", r4), ("R5", r5), ("R7a", r7a), ("R7b", r7b))}
    assert got == {"R1": tx_time, "R2": tx_time, "R3": tx_time, "R4": OLD, "R5": tx_time, "R7a": tx_time, "R7b": tx_time}


@pytest.mark.tc("TC-011")
def test_inventory_last_update_is_set_on_update(pagila):
    tx_time = pagila.execute("select transaction_timestamp()").fetchone()[0]
    copy, old = pagila.execute("select inventory_id, last_update from public.inventory order by inventory_id limit 1").fetchone()
    assert old != tx_time
    pagila.execute("update public.inventory i set store_id = (select min(s.store_id) from public.store s "
                   "where s.store_id <> i.store_id) where inventory_id = %s", (copy,))
    assert pagila.execute("select last_update from public.inventory where inventory_id = %s", (copy,)).fetchone()[0] == tx_time
