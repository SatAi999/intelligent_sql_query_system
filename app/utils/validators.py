from pydantic import ValidationError
from typing import Tuple
from app.schemas.request_schema import QueryRequest

def validate_query_request(data: dict) -> Tuple[bool, str]:
    try:
        QueryRequest(**data)
        return True, ""
    except ValidationError as e:
        return False, str(e)
