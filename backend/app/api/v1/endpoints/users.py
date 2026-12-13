from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.roles import Role

from app.models.user import User

from app.schemas.user import (
    UserResponse,
    UserAdminCreate
)

from app.services.auth_service import AuthService

from app.api.dependencies import require_roles


router = APIRouter(
    prefix="/users",
    tags=["Users"]
)


# Only ADMIN can view all users
@router.get(
    "/",
    response_model=list[UserResponse]
)
def get_all_users(
    db: Session = Depends(get_db),
    current_user: User = Depends(
        require_roles(Role.ADMIN)
    )
):

    return db.query(User).all()


# Only ADMIN can create users with assigned roles
@router.post(
    "/",
    response_model=UserResponse,
    status_code=201
)
def create_user_by_admin(
    user_data: UserAdminCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(
        require_roles(Role.ADMIN)
    )
):

    user = AuthService.register_user(
        db=db,
        full_name=user_data.full_name,
        email=user_data.email,
        password=user_data.password,
        role=user_data.role
    )

    if user is None:

        raise HTTPException(
            status_code=409,
            detail="Email already registered"
        )

    return user


# Only ADMIN can deactivate an account
@router.patch("/{user_id}/deactivate")
def deactivate_user(
    user_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(
        require_roles(Role.ADMIN)
    )
):

    user = db.query(User).filter(
        User.id == user_id
    ).first()

    if not user:

        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    if user.id == current_user.id:

        raise HTTPException(
            status_code=400,
            detail="You cannot deactivate your own account"
        )

    user.is_active = False

    db.commit()

    return {
        "message": "User deactivated successfully"
    }