from pydantic import BaseModel
from datetime import datetime

class EventResponse(BaseModel):
    id: int
    name: str
    venue: str | None
    location: str | None
    date: datetime | None
    is_displayed: bool
    number_of_players: int
    is_happen: bool

    class Config:
        from_attributes = True
