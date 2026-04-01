from sqlalchemy import Column, Integer, Float, DateTime
from datetime import datetime
from app.db.session import Base


class UsageRecord(Base):
    __tablename__ = "usage_records"

    id = Column(Integer, primary_key=True)
    user_id = Column(Integer)
    total_tokens = Column(Integer)
    cost = Column(Float)
    created_at = Column(DateTime, default=datetime.now)
    deleted_at = Column(DateTime, default=None)  # delete time
