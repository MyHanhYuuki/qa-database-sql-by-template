"""Fake psycopg connection for unit tests that need no database: transaction status, xid, settings, query rows."""
from types import SimpleNamespace

import psycopg
from psycopg import pq

TS = pq.TransactionStatus


class FakeCursor:
    def __init__(self, rows):
        self.rows = list(rows)

    def fetchone(self):
        return self.rows[0] if self.rows else None

    def fetchall(self):
        return list(self.rows)


class FakeTransaction:
    """Like psycopg.Transaction: an exception rolls back to the savepoint; psycopg.Rollback is swallowed."""

    def __init__(self, conn):
        self.conn = conn

    def __enter__(self):
        self.conn.log.append("savepoint")
        return self

    def __exit__(self, kind, exc, tb):
        self.conn.log.append("rollback to savepoint" if kind else "release savepoint")
        return kind is not None and issubclass(kind, psycopg.Rollback)


class Seq(list):
    """Rows of successive executions of the same query: [rows of call 1, rows of call 2, …]; the last one repeats."""


class FakeConn:
    """answers: (substring of the SQL, rows or Seq) pairs, the first match wins; xids: values of txid_current() in order."""

    def __init__(self, status=TS.INTRANS, answers=(), xids=(100,), superuser="off", user="qa_test", search_path="public"):
        self.info = SimpleNamespace(transaction_status=status)
        self.answers = list(answers)
        self.xids = list(xids)
        self.settings = {"is_superuser": superuser, "search_path": search_path}
        self.user = user
        self.log = []

    def execute(self, query, params=None):
        q = query if isinstance(query, str) else str(query)
        self.log.append(q)
        if "txid_current" in q:
            return FakeCursor([(self.xids.pop(0) if len(self.xids) > 1 else self.xids[0],)])
        if "is_superuser" in q:
            return FakeCursor([(self.settings["is_superuser"], self.user)])
        if "search_path" in q:
            return FakeCursor([(self.settings["search_path"],)])
        for part, rows in self.answers:
            if part in q:
                if isinstance(rows, Seq):
                    return FakeCursor(rows.pop(0) if len(rows) > 1 else rows[0])
                return FakeCursor(rows)
        return FakeCursor([(1,)])

    def transaction(self):
        return FakeTransaction(self)
