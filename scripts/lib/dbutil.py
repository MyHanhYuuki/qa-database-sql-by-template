"""Connections, baseline (rows + content hash per table), fingerprints, databases copied from a template.

Every identifier is composed with psycopg.sql (never string concatenation, rule SQL-4); every value is a parameter."""
import hashlib

import psycopg
from psycopg import sql

from lib import env

# Tables only (ordinary, partitioned parent); partitions are counted through their parent. Sequences are left out on
# purpose: nextval is not undone by a rollback, so comparing them would turn every insert test red (FG-14).
BASELINE_RELKINDS = ("r", "p")
SYSTEM_SCHEMAS = ("pg_catalog", "information_schema", "pg_toast")
DISPOSABLE_PREFIX = "qa_tmp_"
RUN_PREFIX = "qa_run_"


def connect(dbname, role="test", autocommit=False, root=env.ROOT):
    params = env.conn_params(role, dbname)
    env.assert_target(params["host"], params["port"], root=root)
    return psycopg.connect(**params, autocommit=autocommit)


def connect_admin(dbname, autocommit=False, root=env.ROOT):
    """Role postgres: loading snapshots and migrations only. Tests never call this (check_sql.py rule SQL-2)."""
    return connect(dbname, role="admin", autocommit=autocommit, root=root)


def tables(conn):
    rows = conn.execute(
        "select n.nspname, c.relname from pg_class c join pg_namespace n on n.oid = c.relnamespace "
        "where c.relkind = any(%s) and not c.relispartition and n.nspname <> all(%s) and n.nspname not like %s "
        "order by 1, 2", (list(BASELINE_RELKINDS), list(SYSTEM_SCHEMAS), "pg_temp%")).fetchall()
    return [(s, t) for s, t in rows if not s.startswith("pg_toast_temp")]


def rowcounts(conn):
    return {f"{s}.{t}": conn.execute(sql.SQL("select count(*) from {}").format(sql.Identifier(s, t))).fetchone()[0]
            for s, t in tables(conn)}


# One line per user-defined object, by name (never oid: a copy of the template has other oids). Temporary schemas of
# ended sessions stay in pg_namespace and are left out; sequence values are not part of it (FG-14).
CATALOG_SQL = """
with ns as (
  select oid, nspname from pg_namespace
  where nspname <> all(%(sys)s) and nspname not like 'pg\\_temp\\_%%' and nspname not like 'pg\\_toast\\_temp\\_%%'
)
select 'schema ' || nspname || ' ' || pg_get_userbyid(n.nspowner) || ' ' || coalesce(n.nspacl::text, '')
  from pg_namespace n where n.oid in (select oid from ns)
union all
select 'class ' || ns.nspname || '.' || c.relname || ' ' || c.relkind::text || ' ' || pg_get_userbyid(c.relowner) || ' '
       || coalesce(c.relacl::text, '') || ' ' || case when c.relkind in ('v', 'm') then md5(pg_get_viewdef(c.oid)) else '' end
  from pg_class c join ns on ns.oid = c.relnamespace
union all
select 'column ' || ns.nspname || '.' || c.relname || '.' || a.attname || ' ' || format_type(a.atttypid, a.atttypmod)
       || ' ' || a.attnotnull::text || ' ' || coalesce(pg_get_expr(d.adbin, d.adrelid), '')
  from pg_attribute a join pg_class c on c.oid = a.attrelid join ns on ns.oid = c.relnamespace
  left join pg_attrdef d on d.adrelid = a.attrelid and d.adnum = a.attnum
  where a.attnum > 0 and not a.attisdropped
union all
select 'function ' || ns.nspname || '.' || p.proname || '(' || pg_get_function_identity_arguments(p.oid) || ') '
       || pg_get_userbyid(p.proowner) || ' ' || md5(coalesce(p.prosrc, '')) || ' ' || coalesce(p.proacl::text, '')
  from pg_proc p join ns on ns.oid = p.pronamespace
union all
select 'trigger ' || c.relname || '.' || t.tgname || ' ' || t.tgenabled::text || ' ' || md5(pg_get_triggerdef(t.oid))
  from pg_trigger t join pg_class c on c.oid = t.tgrelid join ns on ns.oid = c.relnamespace where not t.tgisinternal
union all
select 'constraint ' || ns.nspname || '.' || co.conname || ' ' || md5(pg_get_constraintdef(co.oid))
  from pg_constraint co join ns on ns.oid = co.connamespace
union all
select 'type ' || ns.nspname || '.' || t.typname || ' ' || t.typtype::text from pg_type t join ns on ns.oid = t.typnamespace
union all
select 'policy ' || pol.polname || ' ' || pol.polrelid::regclass::text from pg_policy pol
union all
select 'extension ' || extname || ' ' || extversion from pg_extension
"""


def catalog(conn):
    """Fingerprint of the user-defined objects of the database: number of objects and an order-independent hash."""
    rows = [r[0] for r in conn.execute(CATALOG_SQL, {"sys": list(SYSTEM_SCHEMAS)}).fetchall()]
    h = hashlib.md5("\n".join(sorted(rows)).encode("utf-8")).hexdigest()
    return {"rows": len(rows), "hash": h}


def snapshot(conn):
    """Baseline of every table of every user schema (row count and an order-independent hash of the content), plus the
    entry "#catalog": fingerprint of the user-defined objects (a schema, function or view left by a test changes it)."""
    q = sql.SQL("select count(*), md5(coalesce(string_agg(md5(x::text), '' order by md5(x::text)), '')) from {} x")
    res = {}
    for s, t in tables(conn):
        n, h = conn.execute(q.format(sql.Identifier(s, t))).fetchone()
        res[f"{s}.{t}"] = {"rows": n, "hash": h}
    res["#catalog"] = catalog(conn)
    return res


def fingerprint(conn, table, exclude=()):
    """Hash of a table without the excluded columns (e.g. last_update set by a trigger, tooling section 4)."""
    schema, name = table.split(".", 1)
    cols = [r[0] for r in conn.execute(
        "select column_name from information_schema.columns where table_schema = %s and table_name = %s "
        "order by ordinal_position", (schema, name)).fetchall() if r[0] not in set(exclude)]
    if not cols:
        raise ValueError(f"{table}: không còn cột nào để so")
    row = sql.SQL("row({})").format(sql.SQL(", ").join(sql.Identifier(c) for c in cols))
    q = sql.SQL("select md5(coalesce(string_agg(md5({row}::text), '' order by md5({row}::text)), '')) from {t}").format(
        row=row, t=sql.Identifier(schema, name))
    return conn.execute(q).fetchone()[0]


def create_db(name, template, role="test"):
    """CREATE DATABASE needs autocommit (25001); qa_test copies a template marked IS_TEMPLATE and owns the copy."""
    with connect("postgres", role=role, autocommit=True) as c:
        c.execute(sql.SQL("create database {} template {}").format(sql.Identifier(name), sql.Identifier(template)))
    return name


def drop_db(name, role="test"):
    with connect("postgres", role=role, autocommit=True) as c:
        c.execute(sql.SQL("drop database if exists {} with (force)").format(sql.Identifier(name)))


def list_dbs(prefix, role="test"):
    with connect("postgres", role=role, autocommit=True) as c:
        return [r[0] for r in c.execute("select datname from pg_database where datname like %s order by 1",
                                        (prefix.replace("_", r"\_") + "%",)).fetchall()]


def server_info(conn):
    return {"server_version": conn.execute("show server_version").fetchone()[0]}
