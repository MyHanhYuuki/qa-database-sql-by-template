"""False-green cases that need the real database (FG-30 onwards): run after db/load_snapshot.py.

Without QA_DB_TEST_PASSWORD the module is skipped (visible as skipped); with QA_REQUIRE_DB=1 (CI) it fails instead."""
import os
import uuid

import psycopg
import pytest

from lib import dbutil, sqlguard

if not os.environ.get("QA_DB_TEST_PASSWORD"):
    if os.environ.get("QA_REQUIRE_DB") == "1":
        raise RuntimeError("QA_REQUIRE_DB=1 but QA_DB_TEST_PASSWORD is not set: the database guards cannot run")
    pytest.skip("needs the database: set QA_DB_TEST_PASSWORD after db/load_snapshot.py", allow_module_level=True)


@pytest.fixture
def scratch():
    """Disposable copy of the pagila template, owned by qa_test, dropped at the end."""
    name = f"qa_tmp_{uuid.uuid4().hex[:10]}"
    dbutil.create_db(name, "pagila")
    yield name
    dbutil.drop_db(name)


def rentals(name):
    with dbutil.connect(name) as c:
        return c.execute("select count(*) from public.rental").fetchone()[0]


INSERT = ("insert into public.rental(rental_date, inventory_id, customer_id, staff_id) "
          "values (now(), %s, %s, %s) returning rental_id")


def test_fg30_psycopg_transaction_block_without_outer_transaction_commits(scratch):
    # The trap itself (seen in the environment probe): this is why the fixture opens the outer transaction first.
    before = rentals(scratch)
    c = dbutil.connect(scratch)
    with c.transaction():
        c.execute(INSERT, (1, 1, 1))
    c.rollback()
    c.close()
    assert rentals(scratch) == before + 1


def test_fg31_outer_transaction_makes_the_block_a_savepoint(scratch):
    before = rentals(scratch)
    c = dbutil.connect(scratch)
    xid = sqlguard.begin_outer_tx(c)
    with c.transaction():
        c.execute(INSERT, (1, 1, 1))
    sqlguard.check_outer_tx(c, xid)
    c.rollback()
    c.close()
    assert rentals(scratch) == before


@pytest.mark.parametrize("how", ["method", "sql"])
def test_fg32_commit_inside_a_test_is_caught_at_teardown(scratch, how):
    c = dbutil.connect(scratch)
    xid = sqlguard.begin_outer_tx(c)
    c.execute(INSERT, (1, 1, 1))
    if how == "method":
        c.commit()
    else:
        c.execute("commit")
    c.execute("select 1")  # the test goes on: a new transaction starts
    with pytest.raises(sqlguard.GuardError, match="commit"):
        sqlguard.check_outer_tx(c, xid)
    c.rollback()
    c.close()


def test_fg33_sequence_moves_after_rollback_but_baseline_stays_equal(scratch):
    with dbutil.connect(scratch) as c:
        before = dbutil.snapshot(c)
        seq0 = c.execute("select last_value from public.rental_rental_id_seq").fetchone()[0]
        c.rollback()
    c = dbutil.connect(scratch)
    sqlguard.begin_outer_tx(c)
    c.execute(INSERT, (1, 1, 1))
    c.rollback()
    seq1 = c.execute("select last_value from public.rental_rental_id_seq").fetchone()[0]
    after = dbutil.snapshot(c)
    c.rollback()
    c.close()
    assert seq1 > seq0
    assert after == before


def test_fg34_committed_update_with_same_row_count_changes_the_baseline(scratch):
    with dbutil.connect(scratch) as c:
        before = dbutil.snapshot(c)
        c.rollback()
        c.execute("update public.film set rental_rate = rental_rate + 1 where film_id = 1")
        c.commit()
        after = dbutil.snapshot(c)
        c.rollback()
    assert before["public.film"]["rows"] == after["public.film"]["rows"]
    assert before["public.film"]["hash"] != after["public.film"]["hash"]


def test_fg35_fingerprint_without_last_update_still_sees_other_columns(scratch):
    with dbutil.connect(scratch) as c:
        f0 = dbutil.fingerprint(c, "public.film", exclude=["last_update"])
        c.execute("update public.film set last_update = last_update + interval '1 day' where film_id = 2")
        assert dbutil.fingerprint(c, "public.film", exclude=["last_update"]) == f0
        c.execute("update public.film set rental_rate = rental_rate + 1 where film_id = 2")
        assert dbutil.fingerprint(c, "public.film", exclude=["last_update"]) != f0
        c.rollback()


def test_fg36_template_accepts_no_connection():
    with pytest.raises(psycopg.OperationalError, match="not currently accepting connections"):
        dbutil.connect("pagila").close()


def test_fg37_test_role_is_not_superuser_and_cannot_create_in_public(scratch):
    with dbutil.connect(scratch) as c:
        sqlguard.check_role(c)
        with pytest.raises(psycopg.errors.InsufficientPrivilege):
            c.execute("create table public.t_guard(x int)")
        c.rollback()


def test_fg38_fixture_search_path_keeps_public(scratch):
    with dbutil.connect(scratch) as c:
        sqlguard.check_search_path(c.execute("show search_path").fetchone()[0])
        # Pagila functions name tables without a schema: an empty search_path breaks them
        c.execute("set search_path = ''")
        with pytest.raises(psycopg.errors.UndefinedTable):
            c.execute("select public.film_in_stock(1, 1)")
        c.rollback()


def test_fg58_schema_function_view_left_by_a_test_change_the_catalog_baseline(scratch):
    # R8C-08: qa_test owns its copy and can create a schema, a function, a view: only tables were compared before
    with dbutil.connect(scratch) as c:
        before = dbutil.snapshot(c)
        c.rollback()
    with dbutil.connect(scratch, autocommit=True) as c:
        c.execute("create schema leak")
        c.execute("create function leak.f() returns int language sql as 'select 1'")
        c.execute("create view leak.v as select 1 as x")
    with dbutil.connect(scratch) as c:
        after = dbutil.snapshot(c)
        c.rollback()
    assert {k: v for k, v in after.items() if k != "#catalog"} == {k: v for k, v in before.items() if k != "#catalog"}
    assert after["#catalog"]["rows"] > before["#catalog"]["rows"] and after["#catalog"]["hash"] != before["#catalog"]["hash"]


def test_fg58_control_rolled_back_rows_and_temp_tables_keep_the_catalog(scratch):
    with dbutil.connect(scratch) as c:
        before = dbutil.snapshot(c)["#catalog"]
        c.rollback()
        c.execute("create temp table t_tmp(x int)")
        c.execute(INSERT, (1, 1, 1))
        c.rollback()
    with dbutil.connect(scratch) as c:
        assert dbutil.snapshot(c)["#catalog"] == before
        c.rollback()


def test_fg59_superuser_connection_without_the_admin_password_fails(scratch):
    # R8C-05: the environment run_tests.py hands to pytest; a test trying postgres has no password to use
    import subprocess
    import sys

    import run_tests
    code = ("import psycopg, os\n"
            "try:\n"
            "    psycopg.connect(host=os.environ.get('QA_DB_HOST', '127.0.0.1'), port=int(os.environ.get('QA_DB_PORT', '55432')),"
            " user='postgres', dbname='postgres', connect_timeout=5).close()\n"
            "    print('CONNECTED')\n"
            "except psycopg.OperationalError as e:\n"
            "    print('REFUSED', str(e).splitlines()[0][:80])\n")
    p = subprocess.run([sys.executable, "-c", code], env=run_tests.pytest_env(os.environ, {}), capture_output=True, text=True)
    assert p.stdout.startswith("REFUSED"), p.stdout + p.stderr


def test_fg60_exploration_is_read_only_and_leaves_no_database():
    # R8C-09: step 1 explores a disposable copy as qa_test; a write fails (25006), the copy is dropped
    import explore
    before = set(dbutil.list_dbs(""))
    lines, failed = explore.explore("pagila", "select count(*) as n from public.film;\ndelete from public.film;\n")
    assert failed and any("25006" in x for x in lines) and any("| 1000 |" in x for x in lines)
    assert set(dbutil.list_dbs("")) == before
