from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database.session import SessionLocal
from app.schemas.auth import LoginRequest, LoginResponse
from app.services.auth_service import login

router = APIRouter(prefix="/auth", tags=["Auth"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/login", response_model=LoginResponse)
def login_api(data: LoginRequest, db: Session = Depends(get_db)):
    result = login(db, data.username, data.password)
    if not result:
        raise HTTPException(status_code=401, detail="Invalid credentials")

    token, role = result
    return {
        "access_token": token,
        "role": role
    }
