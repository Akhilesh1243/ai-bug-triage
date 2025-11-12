from sqlalchemy import Column, Integer, String, Text, DateTime, func
from backend.app.db import Base

class Issue(Base):
    __tablename__ = "issues"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(255), nullable=False)
    description = Column(Text, nullable=True)
    priority = Column(String(50), default="medium")       # new field
    category = Column(String(100), default="general")     # new field
    created_at = Column(DateTime(timezone=True), server_default=func.now())  # timestamp
