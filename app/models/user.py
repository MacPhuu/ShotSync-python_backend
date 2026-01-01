from sqlalchemy import Column, Integer, String, Boolean, DateTime
from datetime import datetime
from app.database.base import Base

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, unique=True, index=True, nullable=False)
    password = Column(String, nullable=False)
    role = Column(String, nullable=False)  # admin | host | player
    is_active = Column(Boolean, default=True)

    create_date = Column(DateTime, default=datetime.utcnow)
    modify_date = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
