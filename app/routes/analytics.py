from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database.db import SessionLocal
from app.database.models import QueryHistory, Transaction
from datetime import datetime, timedelta

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.get("/query-history")
async def get_query_history(user_id: int, db: Session = Depends(get_db)):
    """Return the last 20 queries for a user."""
    history = db.query(QueryHistory).filter(QueryHistory.user_id == user_id).order_by(QueryHistory.created_at.desc()).limit(20).all()
    return [
        {
            "question": qh.question,
            "generated_sql": qh.generated_sql,
            "query_result": qh.query_result,
            "insight": qh.insight,
            "created_at": qh.created_at
        } for qh in history
    ]

@router.get("/analytics")
async def analytics(user_id: int, db: Session = Depends(get_db)):
    """Return basic analytics for a user: total spend, spend by category, monthly trend."""
    total = db.query(Transaction).filter(Transaction.user_id == user_id).with_entities(Transaction.category, Transaction.amount).all()
    total_spend = sum([t.amount for t in total])
    by_category = {}
    for t in total:
        by_category[t.category] = by_category.get(t.category, 0) + t.amount
    # Monthly trend (last 6 months)
    now = datetime.now()
    monthly = {}
    for i in range(6):
        start = (now - timedelta(days=30*(i+1)))
        end = (now - timedelta(days=30*i))
        msum = db.query(Transaction).filter(Transaction.user_id == user_id, Transaction.transaction_date >= start, Transaction.transaction_date < end).with_entities(Transaction.amount).all()
        monthly[end.strftime('%Y-%m')] = sum([x.amount for x in msum])
    return {
        "total_spend": total_spend,
        "spend_by_category": by_category,
        "monthly_trend": monthly
    }

@router.get("/cost-tracking")
async def cost_tracking(user_id: int, db: Session = Depends(get_db)):
    """Return cost tracking for the user (total, average, highest, lowest transaction)."""
    txns = db.query(Transaction).filter(Transaction.user_id == user_id).with_entities(Transaction.amount).all()
    if not txns:
        return {"total": 0, "average": 0, "highest": 0, "lowest": 0}
    amounts = [t.amount for t in txns]
    return {
        "total": sum(amounts),
        "average": sum(amounts)/len(amounts),
        "highest": max(amounts),
        "lowest": min(amounts)
    }
