from fastapi import FastAPI
from app.api.v1 import auth, events
from app.database.session import engine
from app.database.base import Base

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Event Backend API")

app.include_router(auth.router)
app.include_router(events.router)
