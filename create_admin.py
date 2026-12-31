from sqlalchemy import select

from app.db.database import SessionLocal
from app.models.user import User

email = input("Email to make admin: ").strip().lower()

with SessionLocal() as db:
    user = db.scalar(select(User).where(User.email == email))

    if user is None:
        print("User not found. Register first.")
    else:
        user.role = "admin"
        db.commit()
        print(f"{email} is now an admin.")