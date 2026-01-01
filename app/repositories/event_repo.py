from sqlalchemy.orm import Session
from app.models.event import Event

def get_displayed_events(db: Session):
    return db.query(Event).filter(Event.is_displayed == True).all()
