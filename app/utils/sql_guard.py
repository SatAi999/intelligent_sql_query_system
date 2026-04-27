import re
from typing import Tuple

ALLOWED_TABLE = "transactions"

FORBIDDEN = ["update", "delete", "drop", "alter", "insert"]

SELECT_PATTERN = re.compile(r"^\s*select ", re.IGNORECASE)
TABLE_PATTERN = re.compile(rf"from\s+{ALLOWED_TABLE}", re.IGNORECASE)


def is_safe_sql(sql: str) -> Tuple[bool, str]:
    sql_lower = sql.lower()
    if not SELECT_PATTERN.match(sql_lower):
        return False, "Only SELECT statements are allowed."
    if not TABLE_PATTERN.search(sql_lower):
        return False, f"Query must only access the '{ALLOWED_TABLE}' table."
    for word in FORBIDDEN:
        if word in sql_lower:
            return False, f"Forbidden SQL operation detected: {word.upper()}"
    return True, ""
