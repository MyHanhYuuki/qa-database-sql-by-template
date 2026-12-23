"""One red case per rule of scripts/check_sql.py, and a clean file that passes every rule."""
from pathlib import Path

import pytest

import check_sql

ROOT = Path(__file__).resolve().parents[2]

HEAD = '''import pytest
from psycopg import sql

pytestmark = pytest.mark.feature("f1")
'''

CLEAN = HEAD + '''

@pytest.mark.tc("TC-001")
@pytest.mark.sut("public.film_in_stock")
def test_function(pagila, q):
    got = q.sut(pagila, "select * from public.film_in_stock(%s, %s)", (1, 1))
    want = q.oracle(pagila, "select inventory_id from public.inventory where film_id = %s", (1,))
    assert got == want


@pytest.mark.tc("TC-002")
@pytest.mark.invariant("INV-01")
def test_invariant(chinook, neg):
    rows = neg(chinook, "INV-01", "update public.invoice set total = %s where invoice_id = %s", (-1, 1))
    assert rows


@pytest.mark.tc("TC-003")
def test_identifier(pagila):
    pagila.execute(sql.SQL("select count(*) from {}").format(sql.Identifier("public", "film")))
'''


def rules(text, name="tests/test_x_example.py"):
    return sorted({r for r, _, _ in check_sql.check_source(name, text)})


def test_clean_file_passes_every_rule():
    assert check_sql.check_source("tests/test_x_example.py", CLEAN) == []


def test_sql1_oracle_calls_the_object_under_test():
    bad = CLEAN.replace('"select inventory_id from public.inventory where film_id = %s", (1,)',
                        '"select film_in_stock(%s, %s)", (1, 1)')
    assert rules(bad) == ["SQL-1"]


def test_sql1_oracle_is_the_same_sql_as_the_sut():
    bad = CLEAN.replace('"select inventory_id from public.inventory where film_id = %s", (1,)',
                        '"SELECT *  FROM public.film_in_stock(%s, %s)", (1, 1)')
    assert rules(bad) == ["SQL-1"]


@pytest.mark.parametrize("line", [
    'import os\nPW = os.environ["QA_DB_ADMIN_PASSWORD"]\n',
    'import psycopg\nc = psycopg.connect(host="127.0.0.1", user="postgres")\n',
    'import psycopg\nfrom lib import env\nADMIN = "adm" + "in"\nc = psycopg.connect(**env.conn_params(ADMIN, "postgres"))\n',
    'from lib.dbutil import connect_admin\n',
    'X = "SET ROLE postgres"\n',
])
def test_sql2_superuser_connection_in_tests(line):
    assert "SQL-2" in rules(CLEAN + line)


def test_sql2_applies_to_conftest_too():
    assert "SQL-2" in rules('from lib.dbutil import connect_admin\n', name="tests/conftest.py")


NEG_LINE = '    rows = neg(chinook, "INV-01", "update public.invoice set total = %s where invoice_id = %s", (-1, 1))\n'


def test_sql3_invariant_without_negative_control():
    assert rules(CLEAN.replace(NEG_LINE, "    rows = [1]\n")) == ["SQL-3"]


@pytest.mark.parametrize("body", [
    # R8C-03: a query of the test instead of the casebook id, a call that never runs, an id outside the marker
    '    rows = neg(chinook, "select 1", "select 1")\n',
    '    rows = [1]\n    if False:\n        neg(chinook, "INV-01", "update public.invoice set total = 1")\n',
    '    rows = neg(chinook, "INV-02", "update public.invoice set total = 1")\n',
    '    inv = "INV-01"\n    rows = neg(chinook, inv, "update public.invoice set total = 1")\n',
])
def test_sql3_negative_control_not_tied_to_the_invariant(body):
    assert "SQL-3" in rules(CLEAN.replace(NEG_LINE, body))


@pytest.mark.parametrize("extra", [
    # R8C-03: the run record written by the test, framework code imported or patched
    'def test_x(record_property):\n    record_property("negative_control", "red: forged")\n',
    'def test_x(request):\n    request.node.user_properties.append(("negative_control", "red"))\n',
    'def test_x(monkeypatch):\n    pass\n',
    'from lib import sqlguard\n',
    'from lib.pytest_record import add\n',
    'import importlib\n',
    'pytest_plugins = ["x"]\n',
    "\n".join(["@pytest.fixture", "def neg():", "    return lambda *a: [1]", ""]),
])
def test_sql7_test_file_writes_the_record_or_changes_the_framework(extra):
    assert "SQL-7" in rules(CLEAN + "\n\n" + extra)


def test_sql7_child_conftest_is_refused_even_empty_and_with_an_allow_comment():
    assert rules("x = 1  # check-sql: allow SQL-7: reason\n", name="tests/sub/conftest.py") == ["SQL-7"]
    root_conftest = "\n".join(["import pytest", "", "", "@pytest.fixture", "def neg():", "    return None", ""])
    assert rules(root_conftest, name="tests/conftest.py") == []


def test_sql7_child_conftest_found_by_check_tree(tmp_path):
    (tmp_path / "tests" / "sub").mkdir(parents=True)
    (tmp_path / "tests" / "sub" / "conftest.py").write_text("import pytest\n", encoding="utf-8")
    assert any("SQL-7" in x for x in check_sql.check_tree(tmp_path))


SUT_HEAD = HEAD + '''
SQL = "select * from public.film_in_stock(%s, %s)"


'''
DECOR = "\n".join(['@pytest.mark.tc("TC-004")', '@pytest.mark.sut("public.film_in_stock")', ""])


def sut_file(body):
    return SUT_HEAD + (body.replace("#T\n", DECOR) if "#T\n" in body else DECOR + body)


@pytest.mark.parametrize("body", [
    # R8C-04: the expected value computed by the SUT SQL outside q.oracle, through a constant, a local or a helper
    'def test_t(pagila, q):\n    got = q.sut(pagila, SQL, (1, 1))\n    want = pagila.execute(SQL, (1, 1)).fetchall()\n    assert got == want\n',
    'def test_t(pagila, q):\n    got = q.sut(pagila, SQL, (1, 1))\n    want = q.oracle(pagila, SQL, (1, 1))\n    assert got == want\n',
    'def test_t(pagila, q):\n    s = "select * from public.film_in_stock(1, 1)"\n    got = q.sut(pagila, SQL, (1, 1))\n'
    '    want = q.oracle(pagila, "select inventory_id from public.inventory")\n    assert got == want == pagila.execute(s).fetchall()\n',
    'def helper(c):\n    return c.execute(SQL, (1, 1)).fetchall()\n\n\n#T\n' + 'def test_t(pagila, q):\n'
    '    got = q.sut(pagila, SQL, (1, 1))\n    q.oracle(pagila, "select 1 from public.inventory")\n    assert got == helper(pagila)\n',
    'def test_t(pagila, q, make_sql):\n    got = q.sut(pagila, SQL, (1, 1))\n    want = q.oracle(pagila, make_sql(), (1, 1))\n    assert got == want\n',
    'def test_t(pagila, q):\n    got = q.sut(pagila, SQL, (1, 1))\n    want = pagila.execute("select inventory_id from public.inventory").fetchall()\n'
    '    assert got == want\n',
    'def test_t(pagila, q):\n    got = q.sut(pagila, SQL, (1, 1))\n    assert got\n',
])
def test_sql1_expected_value_not_proven_independent(body):
    assert "SQL-1" in rules(sut_file(body))


def test_sql1_control_oracle_through_a_constant_and_dml_outside_q():
    good = sut_file('def test_t(pagila, q):\n    got = q.sut(pagila, SQL, (1, 1))\n'
                       '    want = q.oracle(pagila, "select inventory_id from public.inventory where film_id = %s", (1,))\n'
                       '    pagila.execute("insert into public.rental(inventory_id) values (%s)", (1,))\n    assert got == want\n')
    assert rules(good) == []


@pytest.mark.parametrize("expr", [
    'f"select * from public.film where film_id = {fid}"',
    '"select * from public.film where film_id = " + str(fid)',
    '"select * from public.film where film_id = %s" % fid',
    '"select * from public.film where film_id = {}".format(fid)',
])
def test_sql4_sql_built_from_data(expr):
    bad = CLEAN + f'''

@pytest.mark.tc("TC-009")
def test_concat(pagila):
    fid = 1
    pagila.execute({expr})
'''
    assert rules(bad) == ["SQL-4"]


def test_sql4_sql_literal_in_a_variable_then_concatenated():
    bad = CLEAN + '''

@pytest.mark.tc("TC-009")
def test_concat(pagila):
    fid = 1
    base = "select * from public.film where film_id = "
    pagila.execute(base + str(fid))
'''
    assert rules(bad) == ["SQL-4"]


def test_sql2_admin_role_as_positional_argument():
    assert "SQL-2" in rules(CLEAN + 'from lib import dbutil\nc = dbutil.connect("x", "admin")\n')


def test_sql4_f_string_sql_in_a_variable():
    bad = CLEAN + '''

@pytest.mark.tc("TC-009")
def test_concat(pagila):
    fid = 1
    query = f"delete from public.film where film_id = {fid}"
    pagila.execute(query)
'''
    assert rules(bad) == ["SQL-4"]


def test_sql5_test_without_feature_or_tc_marker():
    assert rules(CLEAN.replace('pytestmark = pytest.mark.feature("f1")', "")) == ["SQL-5"]
    assert rules(CLEAN.replace('@pytest.mark.tc("TC-003")\n', "")) == ["SQL-5"]


@pytest.mark.parametrize("stmt", ["pagila.commit()", "pagila.autocommit = True", 'pagila.execute("commit")'])
def test_sql6_commit_on_a_rollback_fixture(stmt):
    bad = CLEAN + f'''

@pytest.mark.tc("TC-009")
def test_commit(pagila):
    {stmt}
'''
    assert rules(bad) == ["SQL-6"]


def test_allow_comment_needs_a_reason():
    line = '    pagila.commit()  # check-sql: allow SQL-6'
    bad = "\n".join([CLEAN, "", '@pytest.mark.tc("TC-009")', "def test_commit(pagila):", line, ""])
    assert rules(bad) == ["SQL-6"]
    assert rules(bad.replace("allow SQL-6", "allow SQL-6: lý do ghi ở data-plan")) == []


def test_unit_tests_are_not_checked():
    assert check_sql.check_tree(ROOT, files=["tests/unit/test_check_sql.py"]) == []


def test_starter_tests_pass_the_checker():
    assert check_sql.check_tree(ROOT) == []
