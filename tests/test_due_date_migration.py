"""Migration of the due date of a rental, expand 001 and contract 002 (feature pagila-rental-payment, AC-11, Q19).

Data layer: disposable (destructive tests approved at HITL #2, data-plan.md section 4). Migrations run through the
migrate fixture: run_tests.py runs scripts/migrate.py as the owner of the sample objects on the disposable database;
this process connects only as the test role to read the result (DB-02).

Rule for last_update (data-plan.md section 3): the backfill UPDATE of 001 fires the trigger last_updated, so after down
every column of rental except last_update is as before, and last_update differs on every row."""
import time

import psycopg
import pytest

from lib import dbutil

pytestmark = pytest.mark.feature("pagila-rental-payment")

COLUMN = ("select is_nullable || ' ' || data_type || ' ' || coalesce(column_default, 'no default') from information_schema.columns "
          "where table_schema = 'public' and table_name = 'rental' and column_name = 'due_date'")
FILL_FUNCTION = "select count(*) from pg_proc where proname = 'rental_fill_due_date'"
FILL_TRIGGER = "select count(*) from pg_trigger where tgname = 'rental_fill_due_date' and not tgisinternal"


def catalog_without_version_table(c):
    """Catalog fingerprint of dbutil (every user object by name), without the version table that migrate.py keeps."""
    rows = [r[0] for r in c.execute(dbutil.CATALOG_SQL, {"sys": list(dbutil.SYSTEM_SCHEMAS)}).fetchall()]
    return sorted(r for r in rows if "qa_schema_version" not in r)


def state(db):
    with dbutil.connect(db) as c:
        counts = dbutil.rowcounts(c)
        s = {
            "counts": {k: v for k, v in counts.items() if k != "public.qa_schema_version"},
            "rental_without_last_update": dbutil.fingerprint(c, "public.rental", exclude=["last_update", "due_date"]),
            "rental_all_columns": dbutil.fingerprint(c, "public.rental", exclude=["due_date"]),
            "column": [r[0] for r in c.execute(COLUMN).fetchall()],
            "fill_function": c.execute(FILL_FUNCTION).fetchone()[0],
            "fill_trigger": c.execute(FILL_TRIGGER).fetchone()[0],
            "catalog": catalog_without_version_table(c),
            "last_update": dict(c.execute("select rental_id, last_update from public.rental").fetchall()),
            "versions": [r[0] for r in c.execute("select version from public.qa_schema_version order by 1").fetchall()]
            if "public.qa_schema_version" in counts else [],
        }
        c.rollback()
        return s


EXPAND = ["YES timestamp with time zone no default"]
CONTRACT = ["NO timestamp with time zone no default"]


@pytest.mark.tc("TC-022")
def test_due_date_migration_up_down_up(disposable, migrate):
    db = disposable("pagila")
    v0 = state(db)
    assert v0["column"] == [] and v0["versions"] == []
    # phase by phase: expand up, down, up; contract up, down, up
    migrate("up", db, to=1)
    e1 = state(db)
    assert e1["versions"] == [1] and e1["column"] == EXPAND and e1["fill_function"] == 1 and e1["fill_trigger"] == 1
    migrate("down", db)
    e0 = state(db)
    assert e0["versions"] == [] and e0["column"] == [] and e0["catalog"] == v0["catalog"]
    migrate("up", db, to=1)
    assert state(db)["catalog"] == e1["catalog"]
    migrate("up", db)
    c1 = state(db)
    assert c1["versions"] == [1, 2] and c1["column"] == CONTRACT and c1["fill_function"] == 0 and c1["fill_trigger"] == 0
    migrate("down", db)
    c0 = state(db)
    assert c0["versions"] == [1] and c0["column"] == EXPAND and c0["fill_function"] == 1 and c0["fill_trigger"] == 1
    assert c0["catalog"] == e1["catalog"]  # 002 down gives the catalog of the expand phase back
    assert c0["rental_all_columns"] == c1["rental_all_columns"]  # contract changes no data
    migrate("up", db)
    v1 = state(db)
    assert v1["versions"] == [1, 2] and v1["column"] == CONTRACT and v1["fill_function"] == 0
    assert v1["catalog"] == c1["catalog"]
    assert v1["counts"] == v0["counts"]
    migrate("down", db, to=0)
    v0b = state(db)
    assert v0b["versions"] == [] and v0b["column"] == [] and v0b["fill_function"] == 0 and v0b["fill_trigger"] == 0
    assert v0b["catalog"] == v0["catalog"]
    assert v0b["counts"] == v0["counts"]
    assert v0b["rental_without_last_update"] == v0["rental_without_last_update"]
    # documented exception: only last_update differs, on every row (trigger last_updated during the backfill)
    assert v0b["rental_all_columns"] != v0["rental_all_columns"]
    changed = sum(1 for k, v in v0b["last_update"].items() if v0["last_update"][k] != v)
    assert changed == len(v0["last_update"])
    migrate("up", db)
    v1b = state(db)
    assert v1b["versions"] == [1, 2] and v1b["column"] == CONTRACT and v1b["counts"] == v0["counts"]
    assert v1b["catalog"] == c1["catalog"]
    assert v1b["rental_without_last_update"] == v0["rental_without_last_update"]


FREE_COPY = """
    select i.inventory_id, f.rental_duration from public.inventory i join public.film f on f.film_id = i.film_id
    where not exists (select 1 from public.rental r where r.inventory_id = i.inventory_id and r.return_date is null)
    order by 1 limit 1
    """
OLD_WRITER = ("insert into public.rental(rental_date, inventory_id, customer_id, staff_id, return_date) "
              "values (%s, %s, %s, %s, %s) returning rental_id, due_date")
NEW_WRITER = ("insert into public.rental(rental_date, inventory_id, customer_id, staff_id, return_date, due_date) "
              "values (%s, %s, %s, %s, %s, %s) returning rental_id")


@pytest.mark.tc("TC-023")
def test_old_writer_works_in_expand_and_is_refused_after_contract(disposable, migrate):
    db = disposable("pagila")
    migrate("up", db, to=1)
    with dbutil.connect(db) as c:
        copy, days = c.execute(FREE_COPY).fetchone()
        customer, staff = c.execute("select min(customer_id), min(staff_id) from public.customer, public.staff").fetchone()
        rented = c.execute("select timestamptz '2026-01-10 10:00:00+00'").fetchone()[0]
        returned = c.execute("select timestamptz '2026-01-11 10:00:00+00'").fetchone()[0]
        _, due = c.execute(OLD_WRITER, (rented, copy, customer, staff, returned)).fetchone()
        expected_due = c.execute("select %s::timestamptz + %s * interval '1 day'", (rented, days)).fetchone()[0]
        given = c.execute("select timestamptz '2026-01-20 10:00:00+00'").fetchone()[0]
        later = c.execute("select timestamptz '2026-01-12 10:00:00+00'").fetchone()[0]  # another rental of the copy
        rid = c.execute(NEW_WRITER, (later, copy, customer, staff, given, given)).fetchone()[0]
        kept = c.execute("select due_date from public.rental where rental_id = %s", (rid,)).fetchone()[0]
        c.rollback()
    assert due == expected_due  # expand + old writer: filled by the trigger
    assert kept == given  # expand + new writer: the given value is kept
    migrate("up", db)
    with dbutil.connect(db) as c:
        before = c.execute("select count(*) from public.rental").fetchone()[0]
        with pytest.raises(psycopg.errors.NotNullViolation):  # 23502
            with c.transaction():
                c.execute(OLD_WRITER, (rented, copy, customer, staff, returned))
        assert c.execute("select count(*) from public.rental").fetchone()[0] == before  # nothing written
        assert c.execute(NEW_WRITER, (rented, copy, customer, staff, returned, expected_due)).fetchone()[0] > 0
        c.rollback()
    migrate("down", db)  # back to the expand phase: the old writer works again
    with dbutil.connect(db) as c:
        assert c.execute(OLD_WRITER, (rented, copy, customer, staff, returned)).fetchone()[1] == expected_due
        c.rollback()


@pytest.mark.tc("TC-024")
@pytest.mark.invariant("INV-06")
def test_backfilled_due_date_follows_the_formula(disposable, migrate, neg):
    db = disposable("pagila")
    migrate("up", db, to=1)
    with dbutil.connect(db) as c:
        rental = c.execute("select min(rental_id) from public.rental").fetchone()[0]
        rows = neg(c, "INV-06", "update public.rental set due_date = due_date + interval '1 day' where rental_id = %s",
                   (rental,))
        c.rollback()
    assert [r[0] for r in rows] == [rental]


@pytest.mark.tc("TC-025")
def test_blocked_migration_stops_after_lock_timeout_and_leaves_nothing(disposable, migrate):
    # Limit (review S-02): the lock blocks the first statement of 001 (ALTER TABLE), so the test proves the stop and the
    # clean state, not the rollback of statements already done; migrate.py runs each version in one transaction.
    db = disposable("pagila")
    holder = dbutil.connect(db)
    try:
        holder.execute("select rental_id from public.rental where rental_id = (select min(rental_id) from public.rental) "
                       "for update")
        t0 = time.perf_counter()
        with pytest.raises(AssertionError, match="lock timeout"):
            migrate("up", db)
        waited = time.perf_counter() - t0
    finally:
        holder.rollback()
        holder.close()
    after = state(db)
    assert 4.0 <= waited < 30.0
    assert after["versions"] == [] and after["column"] == [] and after["fill_function"] == 0
