#!/usr/bin/env python3
"""Static checker of the database tests (tests/**/*.py except tests/unit/): python scripts/check_sql.py [file ...]

Rules (exit 1 when any is broken; each rule has a red case in tests/unit/test_check_sql.py):
  SQL-1  oracle independence in a test marked @pytest.mark.sut: the test calls q.sut and q.oracle; the SQL of both is
         a literal or a name bound once to one (else unprovable: error); the oracle repeats no q.sut SQL and names no
         sut object; SQL text naming a sut object is used only as the query of q.sut (not in execute, not in a helper
         of the module the test calls); outside q.sut / q.oracle only DML runs directly (no select, with, call)
  SQL-2  superuser in tests: admin password variable, connect_admin, conn_params, psycopg.connect, user postgres,
         role admin, SET ROLE / SESSION AUTHORIZATION (tests connect with dbutil.connect, the test role)
  SQL-3  a test marked @pytest.mark.invariant("INV-nn") has, for every INV-nn, a call neg(conn, "INV-nn", ...) as a
         statement of the test body (not under if, for, while, try); neg with an id outside the marker
  SQL-4  SQL built from data: f-string, + , % or str.format on SQL text (use parameters %s, psycopg.sql for names)
  SQL-5  a test without @pytest.mark.feature (function or module pytestmark) or without @pytest.mark.tc
  SQL-6  commit, rollback or autocommit on a rollback fixture (pagila, chinook): it would end the outer transaction
  SQL-7  framework integrity: a conftest.py other than tests/conftest.py; outside it, a definition of a framework
         fixture (lib/sqlguard.py FRAMEWORK_FIXTURES), record_property and the other ways to write the run record or
         patch the framework (user_properties, stash, monkeypatch, pytest_plugins, sys.modules), an import of
         sqlguard, pytest_record, casebook, conftest, importlib, or __import__
A line may carry "# check-sql: allow SQL-n: <reason>"; without a reason the comment does not count; SQL-7 has no
exception. The runtime guards (tests/conftest.py, lib/pytest_record.py) check SQL-1, SQL-3 and SQL-7 again in the run.
Limits: the checker reads one file at a time; SQL built in another module, or a helper imported from one, is out of its
reach. Such code is refused at review (pipeline step 4)."""
import ast
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from lib.sqlguard import FRAMEWORK_FIXTURES, ROLLBACK_FIXTURES, normalize  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
ROOT_CONFTEST = "tests/conftest.py"
ALLOW = re.compile(r"#\s*check-sql:\s*allow\s+(SQL-\d)\s*:\s*\S")
SUPERUSER = [
    (re.compile(r"QA_DB_ADMIN_PASSWORD|\bADMIN_PASSWORD\b|\bPGPASS"), "biến mật khẩu của vai quản trị"),
    (re.compile(r"\bconnect_admin\b"), "kết nối quản trị (connect_admin)"),
    (re.compile(r"\bconn_params\s*\(|\bROLES\b"), "tham số kết nối tự dựng (dùng dbutil.connect)"),
    (re.compile(r"\b(psycopg|Connection|AsyncConnection)\.connect\s*\("), "kết nối ngoài dbutil.connect"),
    (re.compile(r"""\buser\s*=\s*["']?postgres\b|["']user["']\s*:\s*["']postgres["']"""), "kết nối bằng vai postgres"),
    (re.compile(r"\brole\s*=\s*[\"']admin[\"']|\bconnect\([^)]*[\"']admin[\"']"), "kết nối bằng vai quản trị"),
    (re.compile(r"\bSET\s+(LOCAL\s+|SESSION\s+)?(ROLE|SESSION\s+AUTHORIZATION)\b", re.I), "đổi vai trong phiên"),
]
SQL_WORDS = re.compile(r"\b(select|insert|update|delete|create|drop|alter|truncate|grant|revoke|from|where|values)\b", re.I)
TX_SQL = re.compile(r"^\s*(commit|rollback|end|abort|begin|start\s+transaction)\b", re.I)
DML = re.compile(r"^\s*(insert|update|delete|merge)\b", re.I)
EXEC = ("execute", "executemany", "cursor", "copy", "stream")
FORBIDDEN_NAMES = {"record_property", "record_testsuite_property", "record_xml_attribute", "user_properties", "stash",
                   "monkeypatch", "pytest_plugins", "__import__", "importlib", "modules"}
FORBIDDEN_MODULES = {"sqlguard", "pytest_record", "casebook", "conftest", "importlib"}


def _mark(node):
    """('name', [string args]) for pytest.mark.name(...) or pytest.mark.name, else None."""
    call = node if isinstance(node, ast.Call) else None
    f = call.func if call else node
    if isinstance(f, ast.Attribute) and isinstance(f.value, ast.Attribute) and f.value.attr == "mark":
        args = [a.value for a in (call.args if call else []) if isinstance(a, ast.Constant) and isinstance(a.value, str)]
        return f.attr, args
    return None


def _module_marks(tree):
    res = []
    for n in tree.body:
        if isinstance(n, ast.Assign) and any(isinstance(t, ast.Name) and t.id == "pytestmark" for t in n.targets):
            vals = n.value.elts if isinstance(n.value, (ast.List, ast.Tuple)) else [n.value]
            res += [m for v in vals if (m := _mark(v))]
    return res


def _sqlish_text(node):
    if isinstance(node, ast.Constant) and isinstance(node.value, str):
        return node.value
    if isinstance(node, ast.JoinedStr):
        return "".join(v.value for v in node.values if isinstance(v, ast.Constant) and isinstance(v.value, str))
    return None


def _sql_names(tree):
    """Names bound anywhere in the file to a string literal that looks like SQL (q = "select … where id = ")."""
    names = set()
    for n in ast.walk(tree):
        if isinstance(n, (ast.Assign, ast.AnnAssign)) and isinstance(n.value, ast.Constant) and isinstance(n.value.value, str) \
                and SQL_WORDS.search(n.value.value):
            for tg in (n.targets if isinstance(n, ast.Assign) else [n.target]):
                if isinstance(tg, ast.Name):
                    names.add(tg.id)
    return names


def _built_sql(node, sql_names=frozenset()):
    """True when node builds SQL text from values: f-string with fields, + or % on SQL text (a literal or a name bound
    to one), str.format on SQL text."""
    if isinstance(node, ast.JoinedStr) and any(isinstance(v, ast.FormattedValue) for v in node.values):
        return bool(SQL_WORDS.search(_sqlish_text(node) or ""))
    if isinstance(node, ast.BinOp) and isinstance(node.op, (ast.Add, ast.Mod)):
        sides = [_sqlish_text(node.left), _sqlish_text(node.right)]
        named = [isinstance(x, ast.Name) and x.id in sql_names for x in (node.left, node.right)]
        return any(s and SQL_WORDS.search(s) for s in sides) or any(named)
    if (isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute) and node.func.attr == "format"
            and isinstance(node.func.value, ast.Constant) and isinstance(node.func.value.value, str)):
        return bool(SQL_WORDS.search(node.func.value.value))
    return False


def _calls(fn, attr):
    return [n for n in ast.walk(fn) if isinstance(n, ast.Call) and (
        (isinstance(n.func, ast.Attribute) and n.func.attr == attr) or (isinstance(n.func, ast.Name) and n.func.id == attr))]


def _first_str(call, index):
    a = call.args[index] if len(call.args) > index else None
    return a.value if isinstance(a, ast.Constant) and isinstance(a.value, str) else None


def _str_bindings(body):
    """{name: text} of names bound in a block (not in nested functions or classes). A name bound once to a string
    literal maps to the text; bound twice or to any other value it maps to None (its text cannot be proven)."""
    res = {}

    def visit(n):
        if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef, ast.Lambda)):
            return
        if isinstance(n, (ast.Assign, ast.AnnAssign, ast.AugAssign, ast.For, ast.With, ast.NamedExpr)):
            targets = n.targets if isinstance(n, ast.Assign) else [n.target] if hasattr(n, "target") else \
                [i.optional_vars for i in n.items if i.optional_vars is not None]
            val = getattr(n, "value", None) if isinstance(n, (ast.Assign, ast.AnnAssign, ast.NamedExpr)) else None
            for tg in targets:
                for name in [x for x in ast.walk(tg) if isinstance(x, ast.Name)]:
                    ok = tg is name and isinstance(val, ast.Constant) and isinstance(val.value, str) and name.id not in res
                    res[name.id] = val.value if ok else None
        for c in ast.iter_child_nodes(n):
            visit(c)

    for st in body:
        visit(st)
    return res


def _resolve(node, scopes):
    """Text of a string literal, or of a name bound once to one (function scope first, then module); None otherwise."""
    if isinstance(node, ast.Constant) and isinstance(node.value, str):
        return node.value
    if isinstance(node, ast.Name):
        for sc in scopes:
            if node.id in sc:
                return sc[node.id]
    return None


def _arg(call, index, name):
    if len(call.args) > index:
        return call.args[index]
    return next((k.value for k in call.keywords if k.arg == name), None)


def _names_object(text, objs):
    t = normalize(text)
    for o in objs:
        if any(re.search(rf"(?<![\w.]){re.escape(x)}(?!\w)", t) for x in {o, o.split('.')[-1]}):
            return o
    return None


def _is_q(call, attr):
    f = getattr(call, "func", None) if isinstance(call, ast.Call) else None
    return isinstance(f, ast.Attribute) and f.attr == attr and isinstance(f.value, ast.Name) and f.value.id == "q"


def _check_sut(fn, suts, scopes, module_fns, add):
    """SQL-1 for one test marked sut (module docstring)."""
    sut_calls = [c for c in ast.walk(fn) if _is_q(c, "sut")]
    oracle_calls = [c for c in ast.walk(fn) if _is_q(c, "oracle")]
    if not sut_calls or not oracle_calls:
        add("SQL-1", fn.lineno, f"{fn.name}: test có marker sut phải gọi q.sut và q.oracle (kỳ vọng từ oracle)")
    sut_sql, sut_args = set(), set()
    for c in sut_calls:
        a = _arg(c, 1, "query")
        sut_args.add(id(a))
        text = _resolve(a, scopes)
        if text is None:
            add("SQL-1", c.lineno, "SQL của q.sut không xác định tĩnh được (dùng chuỗi hay hằng gán một lần)")
        else:
            sut_sql.add(normalize(text))
    for c in oracle_calls:
        text = _resolve(_arg(c, 1, "query"), scopes)
        if text is None:
            add("SQL-1", c.lineno, "SQL của q.oracle không xác định tĩnh được: không chứng minh được oracle độc lập")
            continue
        if normalize(text) in sut_sql:
            add("SQL-1", c.lineno, "oracle chạy lại đúng câu SQL đang test")
        if (obj := _names_object(text, suts)):
            add("SQL-1", c.lineno, f"oracle gọi đối tượng đang test {obj}")
    called = {c.func.id for c in ast.walk(fn) if isinstance(c, ast.Call) and isinstance(c.func, ast.Name)}
    bodies = [fn] + [module_fns[n] for n in sorted(called) if n in module_fns]
    for body in bodies:
        local = [_str_bindings(body.body)] + scopes[1:] if body is not fn else scopes
        for c in ast.walk(body):
            if not (isinstance(c, ast.Call) and isinstance(c.func, ast.Attribute) and c.func.attr in EXEC):
                continue
            text = _resolve(_arg(c, 0, "query"), local)
            if text is None:
                add("SQL-1", c.lineno, f"{c.func.attr} với SQL không xác định tĩnh được trong test có marker sut")
            elif not DML.match(text):
                add("SQL-1", c.lineno, "truy vấn đọc ngoài q.sut / q.oracle trong test có marker sut")
        # SQL text that names a sut object: only as the query of q.sut
        for n in ast.walk(body):
            if id(n) in sut_args:
                continue
            if isinstance(n, ast.Constant) and isinstance(n.value, str):
                text = n.value
            elif isinstance(n, ast.Name) and isinstance(n.ctx, ast.Load):
                text = _resolve(n, local)
            else:
                continue
            if text and SQL_WORDS.search(text) and (obj := _names_object(text, suts)):
                add("SQL-1", n.lineno, f"SQL gọi {obj} ngoài q.sut (kỳ vọng phải từ oracle độc lập)")


def _top_statements(fn):
    """Statements of the test body and of with blocks in it; not those under if, for, while, try."""
    out, todo = [], list(fn.body)
    while todo:
        st = todo.pop(0)
        out.append(st)
        if isinstance(st, (ast.With, ast.AsyncWith)):
            todo = list(st.body) + todo
    return out


def _neg_calls(st):
    v = st.test if isinstance(st, ast.Assert) else getattr(st, "value", None) \
        if isinstance(st, (ast.Expr, ast.Assign, ast.AnnAssign)) else None
    return [c for c in ast.walk(v) if isinstance(c, ast.Call) and isinstance(c.func, ast.Name) and c.func.id == "neg"] if v else []


def _check_framework(name, tree, add):
    """SQL-7 for a file of tests/ other than tests/conftest.py."""
    if Path(name).name == "conftest.py":
        add("SQL-7", 1, "conftest.py ngoài tests/conftest.py: fixture của khung chỉ định nghĩa ở tests/conftest.py")
    for n in ast.walk(tree):
        if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef)) and n.name in FRAMEWORK_FIXTURES:
            add("SQL-7", n.lineno, f"định nghĩa lại fixture {n.name} của khung")
        what = n.id if isinstance(n, ast.Name) else n.attr if isinstance(n, ast.Attribute) else \
            n.arg if isinstance(n, ast.arg) else None
        if what in FORBIDDEN_NAMES:
            add("SQL-7", n.lineno, f"{what}: test không tự ghi hồ sơ lần chạy, không sửa khung")
        if isinstance(n, (ast.Import, ast.ImportFrom)):
            mods = [a.name for a in n.names] + ([n.module] if isinstance(n, ast.ImportFrom) and n.module else [])
            if any(part in FORBIDDEN_MODULES for m in mods for part in m.split(".")):
                add("SQL-7", n.lineno, f"import {', '.join(mods)}: test không dùng trực tiếp mã của khung")


def check_source(name, text):
    lines = text.replace("\r", "").split("\n")
    out = []

    def add(rule, line, msg):
        allowed = ALLOW.findall(lines[line - 1]) if 0 < line <= len(lines) else []
        if rule not in allowed or rule == "SQL-7":
            out.append((rule, line, msg))

    for i, l in enumerate(lines, 1):
        for rx, what in SUPERUSER:
            if rx.search(l):
                add("SQL-2", i, f"{what}: test chạy bằng vai test, không superuser")
    try:
        tree = ast.parse(text)
    except SyntaxError as e:
        return [("SQL-0", e.lineno or 0, f"không phân tích được: {e.msg}")]
    sql_names = _sql_names(tree)
    for n in ast.walk(tree):
        if _built_sql(n, sql_names):
            add("SQL-4", n.lineno, "SQL ghép từ dữ liệu: dùng tham số %s, tên bảng / cột bằng psycopg.sql")
    if Path(name).as_posix() == ROOT_CONFTEST:
        return sorted(set(out), key=lambda x: (x[1], x[0]))
    _check_framework(name, tree, add)
    module = _module_marks(tree)
    module_scope = _str_bindings(tree.body)
    module_fns = {n.name: n for n in tree.body if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef))}
    fns = [n for n in ast.walk(tree) if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef)) and n.name.startswith("test_")]
    for fn in fns:
        marks = module + [m for d in fn.decorator_list if (m := _mark(d))]
        names = {m[0] for m in marks}
        if "feature" not in names or "tc" not in names:
            add("SQL-5", fn.lineno, f"{fn.name}: thiếu marker feature hay tc (run_tests chọn test, RTM đọc mã TC)")
        suts = [a.lower() for m in marks if m[0] == "sut" for a in m[1]]
        scopes = [_str_bindings(fn.body), module_scope]
        if suts:
            _check_sut(fn, suts, scopes, module_fns, add)
        invs = [a for m in marks if m[0] == "invariant" for a in m[1]]
        covered = {_resolve(_arg(c, 1, "inv"), []) for st in _top_statements(fn) for c in _neg_calls(st)}
        for c in _calls(fn, "neg") + _calls(fn, "negative_control"):
            inv = _resolve(_arg(c, 1, "inv"), [])
            if inv not in invs:
                add("SQL-3", c.lineno, f"neg với mã {inv!r}: mã phải là chuỗi INV-nn có trong marker invariant")
        for inv in invs:
            if inv not in covered:
                add("SQL-3", fn.lineno, f'{fn.name}: thiếu neg(conn, "{inv}", …) ở thân test (đối chứng âm của bất biến)')
        params = {a.arg for a in fn.args.args} & set(ROLLBACK_FIXTURES)
        for n in ast.walk(fn):
            if isinstance(n, ast.Call) and isinstance(n.func, ast.Attribute) and isinstance(n.func.value, ast.Name) \
                    and n.func.value.id in params:
                if n.func.attr in ("commit", "rollback") or (n.func.attr == "execute" and TX_SQL.match(_first_str(n, 0) or "")):
                    add("SQL-6", n.lineno, f"{n.func.value.id}: kết thúc giao dịch ngoài của fixture rollback")
            if isinstance(n, ast.Assign) and any(isinstance(t, ast.Attribute) and t.attr == "autocommit"
                                                 and isinstance(t.value, ast.Name) and t.value.id in params for t in n.targets):
                add("SQL-6", n.lineno, "autocommit trên fixture rollback")
    return sorted(set(out), key=lambda x: (x[1], x[0]))


def check_tree(root=ROOT, files=None):
    root = Path(root)
    if files is None:
        files = [p.relative_to(root).as_posix() for p in sorted((root / "tests").rglob("*.py"))]
    res = []
    for f in files:
        if f.startswith("tests/unit/") or "__pycache__" in f:
            continue
        for rule, line, msg in check_source(f, (root / f).read_text(encoding="utf-8")):
            res.append(f"{f}:{line} {rule} {msg}")
    return res


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    issues = check_tree(ROOT, files=argv or None)
    for i in issues:
        print(f"❌ {i}")
    print(f"check_sql: {len(issues)} lỗi")
    return 1 if issues else 0


if __name__ == "__main__":
    from lib import utf8_console
    utf8_console()
    sys.exit(main())
