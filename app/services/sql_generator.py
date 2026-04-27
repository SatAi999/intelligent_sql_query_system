import re
from datetime import datetime, timedelta
from typing import Tuple, Dict, Any

CATEGORY_KEYWORDS = ["food", "travel", "shopping", "utilities", "entertainment", "health", "education", "other"]
AGG_FUNCS = {
    "sum": ["total", "sum", "spend", "spent"],
    "avg": ["average", "avg", "mean"],
    "count": ["count", "number of", "how many"],
    "max": ["max", "maximum", "highest", "most"],
    "min": ["min", "minimum", "lowest", "least"]
}

def parse_question(question: str, user_id: int) -> Tuple[str, Dict[str, Any]]:
    q = question.lower()
    params = {"user_id": user_id}
    sql = ""
    # Category
    category = None
    for cat in CATEGORY_KEYWORDS:
        if cat in q:
            category = cat
            break
    # Date range
    if "last month" in q:
        now = datetime.now()
        first = now.replace(day=1) - timedelta(days=1)
        last_month = first.replace(day=1)
        params["start_date"] = last_month.strftime("%Y-%m-01")
        params["end_date"] = first.strftime("%Y-%m-%d 23:59:59")
        date_filter = "AND transaction_date BETWEEN :start_date AND :end_date"
    elif "this month" in q:
        now = datetime.now()
        start = now.replace(day=1)
        params["start_date"] = start.strftime("%Y-%m-%d")
        params["end_date"] = now.strftime("%Y-%m-%d 23:59:59")
        date_filter = "AND transaction_date BETWEEN :start_date AND :end_date"
    else:
        date_filter = ""
    # Aggregation
    agg = None
    for func, keys in AGG_FUNCS.items():
        for k in keys:
            if k in q:
                agg = func
                break
        if agg:
            break
    # GROUP BY
    if "group by category" in q or "grouped by category" in q:
        sql = "SELECT category, SUM(amount) as total FROM transactions WHERE user_id = :user_id "
        if date_filter:
            sql += f" {date_filter}"
        sql += " GROUP BY category"
        return sql, params
    # Highest spending category
    if "highest spending category" in q or "most spent category" in q:
        sql = "SELECT category, SUM(amount) as total FROM transactions WHERE user_id = :user_id "
        if date_filter:
            sql += f" {date_filter}"
        sql += " GROUP BY category ORDER BY total DESC LIMIT 1"
        return sql, params
    # Basic aggregations
    if agg == "sum":
        sql = "SELECT SUM(amount) FROM transactions WHERE user_id = :user_id"
        if category:
            sql += " AND category = :category"
            params["category"] = category
        if date_filter:
            sql += f" {date_filter}"
        return sql, params
    if agg == "avg":
        sql = "SELECT AVG(amount) FROM transactions WHERE user_id = :user_id"
        if category:
            sql += " AND category = :category"
            params["category"] = category
        if date_filter:
            sql += f" {date_filter}"
        return sql, params
    if agg == "count":
        sql = "SELECT COUNT(*) FROM transactions WHERE user_id = :user_id"
        if category:
            sql += " AND category = :category"
            params["category"] = category
        if date_filter:
            sql += f" {date_filter}"
        return sql, params
    if agg == "max":
        sql = "SELECT MAX(amount) FROM transactions WHERE user_id = :user_id"
        if category:
            sql += " AND category = :category"
            params["category"] = category
        if date_filter:
            sql += f" {date_filter}"
        return sql, params
    if agg == "min":
        sql = "SELECT MIN(amount) FROM transactions WHERE user_id = :user_id"
        if category:
            sql += " AND category = :category"
            params["category"] = category
        if date_filter:
            sql += f" {date_filter}"
        return sql, params
    # Fallback
    raise ValueError("Unsupported or ambiguous question. Please rephrase.")
