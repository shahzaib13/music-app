from datetime import date, datetime
from typing import Annotated
from uuid import UUID

from pydantic import BaseModel, ConfigDict, EmailStr, Field, HttpUrl, field_validator

from .user import Dob, Email, FullName, Password, Phone, UserRequest

Bio = Annotated[str, Field(max_length=500)]
Genre = Annotated[str, Field(min_length=2, max_length=50)]


class Creator(BaseModel):
    """Main creator schema used inside the backend. Never return this to the app."""
    model_config = ConfigDict(from_attributes=True)

    uid: UUID
    full_name: str
    email: EmailStr
    password_hash: str
    dob: date
    phone: str | None = None
    profilepic_url: str | None = None
    bio: str | None = None
    genre: str | None = None
    created_at: datetime
    updated_at: datetime


# ---------- Request models ----------
class CreatorSignup(UserRequest):
    full_name: FullName
    email: Email
    password: Password
    dob: Dob
    phone: Phone | None = None
    bio: Bio | None = None
    genre: Genre | None = None


class CreatorLogin(UserRequest):
    email: Email
    password: Annotated[str, Field(min_length=1, max_length=128)]


class CreatorUpdate(UserRequest):
    full_name: FullName | None = None
    dob: Dob | None = None
    phone: Phone | None = None
    profilepic_url: HttpUrl | None = None
    bio: Bio | None = None
    genre: Genre | None = None

    @field_validator("full_name", "dob")
    @classmethod
    def not_null(cls, value):
        if value is None:
            raise ValueError("This field cannot be empty")
        return value


# ---------- Response model (no password) ----------
class CreatorResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    uid: UUID
    full_name: str
    email: EmailStr
    dob: date
    phone: str | None = None
    profilepic_url: str | None = None
    bio: str | None = None
    genre: str | None = None
    created_at: datetime
    updated_at: datetime