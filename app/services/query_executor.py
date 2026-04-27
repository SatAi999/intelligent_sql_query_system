from sqlalchemy.orm import Session
from sqlalchemy import text
from typing import Any
from app.utils.sql_guard import is_safe_sql

class QueryExecutionError(Exception):
    pass

def execute_query(db: Session, sql: str, params: dict) -> Any:
    safe, reason = is_safe_sql(sql)
    if not safe:
        raise QueryExecutionError(reason)
    try:
        result = db.execute(text(sql), params)
        rows = result.fetchall()
        # If result is a single value (e.g., SUM, COUNT)
        if len(rows) == 1 and len(rows[0]) == 1:
            return rows[0][0]
        # If result is a list of tuples (e.g., GROUP BY)
        if rows and hasattr(rows[0], '_mapping'):
            return [dict(row._mapping) for row in rows]
        return rows
    except Exception as e:
        raise QueryExecutionError(str(e))
