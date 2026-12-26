from datetime import date, datetime
from typing import Annotated
from uuid import UUID

from pydantic import (AfterValidator, BaseModel, ConfigDict, EmailStr, Field,
                      HttpUrl, field_validator)


def _past(value: date) -> date:
    if value >= date.today():
        raise ValueError("Date of birth must be in the past")
    return value


Email = Annotated[EmailStr, AfterValidator(str.lower)]
Password = Annotated[str, Field(min_length=8, max_length=128)]
FullName = Annotated[str, Field(min_length=2, max_length=100)]
Phone = Annotated[str, Field(pattern=r"^\+?\d{10,15}$")]
Dob = Annotated[date, AfterValidator(_past)]


class User(BaseModel):
    """Main user schema used inside the backend. Never return this to the app."""
    model_config = ConfigDict(from_attributes=True)

    uid: UUID
    full_name: str
    email: EmailStr
    password_hash: str
    dob: date
    phone: str | None = None
    profilepic_url: str | None = None
    created_at: datetime
    updated_at: datetime


# ---------- Request models ----------
class UserRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")

    @field_validator("full_name", "phone", "bio", "genre", mode="before", check_fields=False)
    @classmethod
    def strip_text(cls, value):
        return value.strip() if isinstance(value, str) else value


class UserSignup(UserRequest):
    full_name: FullName
    email: Email
    password: Password
    dob: Dob
    phone: Phone | None = None


class UserLogin(UserRequest):
    email: Email
    password: Annotated[str, Field(min_length=1, max_length=128)]


class UserUpdate(UserRequest):
    full_name: FullName | None = None
    dob: Dob | None = None
    phone: Phone | None = None
    profilepic_url: HttpUrl | None = None

    @field_validator("full_name", "dob")
    @classmethod
    def not_null(cls, value):
        if value is None:
            raise ValueError("This field cannot be empty")
        return value


# ---------- Response model (no password) ----------
class UserResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    uid: UUID
    full_name: str
    email: EmailStr
    dob: date
    phone: str | None = None
    profilepic_url: str | None = None
    created_at: datetime
    updated_at: datetime