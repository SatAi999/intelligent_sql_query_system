from sqlalchemy import Column, Integer, Float, String, DateTime
from .db import Base
import datetime

class Transaction(Base):
    __tablename__ = "transactions"
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, index=True, nullable=False)
    amount = Column(Float, nullable=False)
    category = Column(String, nullable=False)
    merchant = Column(String, nullable=False)
    transaction_date = Column(DateTime, default=datetime.datetime.utcnow)

class QueryHistory(Base):
    __tablename__ = "query_history"
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, index=True, nullable=False)
    question = Column(String, nullable=False)
    generated_sql = Column(String, nullable=False)
    query_result = Column(String, nullable=True)
    insight = Column(String, nullable=True)
    created_at = Column(DateTime, default=datetime.datetime.utcnow)
