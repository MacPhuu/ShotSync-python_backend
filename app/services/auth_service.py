from sqlalchemy.orm import Session
from app.repositories.user_repo import get_user_by_username
from app.core.security import verify_password
from app.core.jwt import create_access_token

def login(db: Session, username: str, password: str):
    user = get_user_by_username(db, username)
    if not user:
        return None

    if not verify_password(password, user.password):
        return None

    token = create_access_token({
        "sub": user.username,
        "role": user.role
    })

    return token, user.role
