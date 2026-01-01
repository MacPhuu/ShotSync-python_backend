from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database.session import SessionLocal
from app.schemas.event import EventResponse
from app.repositories.event_repo import get_displayed_events

router = APIRouter(prefix="/events", tags=["Events"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.get("/", response_model=list[EventResponse])
def list_events(db: Session = Depends(get_db)):
    return get_displayed_events(db)
