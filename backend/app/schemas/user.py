from pydantic import BaseModel, EmailStr, Field, ConfigDict

from app.core.roles import Role


class UserRegister(BaseModel):

    full_name: str = Field(min_length=2, max_length=150)

    email: EmailStr

    password: str = Field(min_length=12, max_length=128)


class UserAdminCreate(BaseModel):

    full_name: str = Field(min_length=2, max_length=150)

    email: EmailStr

    password: str = Field(min_length=12, max_length=128)

    role: Role


class UserResponse(BaseModel):

    id: int

    full_name: str

    email: EmailStr

    role: Role

    is_active: bool

    model_config = ConfigDict(from_attributes=True)