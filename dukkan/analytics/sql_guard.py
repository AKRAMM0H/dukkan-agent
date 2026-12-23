"""Lab 3c: decide whether a query may run. Parse it; never string-match.

A query passes only if it is:
- exactly one statement (no "SELECT ...; DROP ..."),
- a SELECT (optionally with WITH ... or UNION of SELECTs), nothing that writes or changes settings,
- reading only the allowed tables.
A LIMIT is added when the query has none. The read-only connection and the
timeout in tools.py are the second line of defence if this check ever misses something.
"""
from __future__ import annotations

import sqlglot
from sqlglot import exp

from dukkan import config

ALLOWED_TABLES = {"orders", "order_items", "products", "deliveries", "returns"}


class QueryRejected(ValueError):
    pass


def check_query(query: str, limit: int | None = None) -> str:
    """Return the SQL that will run (with a LIMIT), or raise QueryRejected with a reason."""
    limit = limit or config.SQL_ROW_LIMIT
    # TODO (Lab 3c, step 2):
    # 1. statements = sqlglot.parse(query, read="sqlite"); a ParseError -> QueryRejected
    # 2. exactly one statement, else QueryRejected
    # 3. it must be exp.Select (or exp.Union of selects); anything else -> QueryRejected
    #    also reject if any node inside is exp.Insert/Update/Delete/Drop/Create/Alter/Command/Pragma
    # 4. tables = {t.name.lower() for t in stmt.find_all(exp.Table)} minus the names of CTEs
    #    (stmt.find_all(exp.CTE)); any table outside ALLOWED_TABLES -> QueryRejected
    # 5. if there's no LIMIT, add one: stmt = stmt.limit(limit)
    # 6. return stmt.sql(dialect="sqlite")
    raise NotImplementedError("Lab 3c step 2")
