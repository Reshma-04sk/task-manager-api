from sqlalchemy import Column, Integer, String, Boolean, ForeignKey, DateTime
from database import Base
from datetime import datetime

class Task(Base):
    __tablename__ = "tasks"

    id          = Column(Integer, primary_key=True, index=True)
    title       = Column(String, nullable=False)
    description = Column(String)
    completed   = Column(Boolean, default=False)
    priority    = Column(String, default="medium")
    due_date    = Column(String, nullable=True)
    created_at  = Column(String, default=str(datetime.utcnow()))
    user_id     = Column(Integer, ForeignKey("users.id"), nullable=False)