from pydantic import BaseModel
from typing import Any, Optional

class QueryResponse(BaseModel):
    question: str
    generated_sql: str
    query_result: Any
    insight: str
    cached: bool
