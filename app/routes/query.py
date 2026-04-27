from fastapi import APIRouter, Depends, HTTPException, status, Request, BackgroundTasks
from sqlalchemy.orm import Session
from app.schemas.request_schema import QueryRequest
from app.schemas.response_schema import QueryResponse
from app.database.db import SessionLocal
from app.services import sql_generator, query_executor, llm_service, cache_service
from app.utils.validators import validate_query_request
from app.database.models import QueryHistory
import asyncio
import time

router = APIRouter()


@router.get("/models")
async def list_gemini_models():
    import os
    import google.genai as genai
    try:
        client = genai.Client(api_key=os.getenv("GOOGLE_API_KEY"))
        models = client.models.list()
        return {"models": [str(m) for m in models]}
    except Exception as e:
        return {"error": str(e)}

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/query", response_model=QueryResponse)
async def query_endpoint(request: Request, body: QueryRequest, db: Session = Depends(get_db), background_tasks: BackgroundTasks = None, async_process: bool = False):
    start_time = time.time()
    # Input validation
    valid, err = validate_query_request(body.dict())
    if not valid:
        raise HTTPException(status_code=400, detail=err)
    user_id = body.user_id
    question = body.question
    # Check cache
    cached = cache_service.get_cache(user_id, question)
    if cached:
        cached["cached"] = True
        return cached
    # Generate SQL
    try:
        sql, params = sql_generator.parse_question(question, user_id)
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Could not parse question: {str(e)}")
    # Execute SQL
    try:
        result = query_executor.execute_query(db, sql, params)
        if result is None or (isinstance(result, list) and not result):
            raise HTTPException(status_code=404, detail="No results found.")
    except query_executor.QueryExecutionError as e:
        raise HTTPException(status_code=400, detail=f"SQL execution error: {str(e)}")
    # LLM Insight
    async def process_and_save():
        try:
            insight = await llm_service.generate_insight(question, sql, result)
        except Exception as e:
            insight = "Could not generate insight."
        try:
            qh = QueryHistory(
                user_id=user_id,
                question=question,
                generated_sql=sql,
                query_result=str(result),
                insight=insight
            )
            db.add(qh)
            db.commit()
        except Exception:
            db.rollback()
        response = {
            "question": question,
            "generated_sql": sql,
            "query_result": result,
            "insight": insight,
            "cached": False
        }
        cache_service.set_cache(user_id, question, response)
        elapsed = time.time() - start_time
        response["request_time_sec"] = round(elapsed, 3)
        return response

    if async_process and background_tasks is not None:
        background_tasks.add_task(asyncio.create_task, process_and_save())
        return {
            "question": question,
            "generated_sql": sql,
            "query_result": result,
            "insight": "Processing asynchronously. Check query history for result.",
            "cached": False,
            "request_time_sec": round(time.time() - start_time, 3)
        }
    else:
        return await process_and_save()
