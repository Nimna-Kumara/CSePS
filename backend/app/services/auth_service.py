from sqlalchemy.orm import Session

from app.models.user import User
from app.core.roles import Role
from app.core.security import (
    hash_password,
    verify_password
)


class AuthService:

    @staticmethod
    def register_user(
        db: Session,
        full_name: str,
        email: str,
        password: str,
        role: Role = Role.BIDDER
    ):

        email = email.lower()

        existing_user = db.query(User).filter(
            User.email == email
        ).first()

        if existing_user:
            return None

        hashed_password = hash_password(password)

        new_user = User(
            full_name=full_name,
            email=email,
            hashed_password=hashed_password,
            role=role
        )

        db.add(new_user)
        db.commit()
        db.refresh(new_user)

        return new_user

    @staticmethod
    def authenticate_user(
        db: Session,
        email: str,
        password: str
    ):

        user = db.query(User).filter(
            User.email == email.lower()
        ).first()

        if not user:
            return None

        if not verify_password(
            password,
            user.hashed_password
        ):
            return None

        if not user.is_active:
            return None

        return user