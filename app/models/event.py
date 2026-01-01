from sqlalchemy import Column, Integer, String, Boolean, DateTime
from datetime import datetime
from app.database.base import Base

class Event(Base):
    __tablename__ = "events"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    venue = Column(String)
    location = Column(String)
    date = Column(DateTime)

    is_displayed = Column(Boolean, default=True)
    number_of_players = Column(Integer, default=0)
    is_happen = Column(Boolean, default=False)

    create_at = Column(DateTime, default=datetime.utcnow)
    update_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
