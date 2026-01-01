from sqlalchemy.orm import Session
from app.database.session import engine, SessionLocal
from app.database.base import Base
from app.models.user import User
from app.models.event import Event
from app.core.security import hash_password
from datetime import datetime


def init_db():
    # 1. Tạo bảng
    Base.metadata.create_all(bind=engine)

    db: Session = SessionLocal()

    try:
        # 2. Tạo admin mặc định nếu chưa tồn tại
        admin = db.query(User).filter(User.username == "admin").first()
        if not admin:
            admin = User(
                username="admin",
                password=hash_password("admin123"),
                role="admin",
                is_active=True,
                create_date=datetime.utcnow()
            )
            db.add(admin)
            print("✅ Created default admin user")

        # 3. Seed event mẫu (nếu cần)
        event_exists = db.query(Event).first()
        if not event_exists:
            event = Event(
                name="Opening Ceremony",
                venue="Main Hall",
                location="Hanoi",
                date=datetime.utcnow(),
                is_displayed=True,
                number_of_players=100,
                is_happen=False
            )
            db.add(event)
            print("✅ Created sample event")

        db.commit()

    except Exception as e:
        db.rollback()
        print("❌ Init DB error:", e)
    finally:
        db.close()


if __name__ == "__main__":
    init_db()
