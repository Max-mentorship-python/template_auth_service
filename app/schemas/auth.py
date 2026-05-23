import uuid

from pydantic import BaseModel, EmailStr, field_validator


class RegisterRequest(BaseModel):
    email: EmailStr
    password: str

    @field_validator("email")
    @classmethod
    def email_must_be_present(cls, value: str) -> str:
        if not value:
            raise ValueError("email is required")
        return value

    @field_validator("password")
    @classmethod
    def password_must_be_present(cls, value: str) -> str:
        if not value:
            raise ValueError("password is required")
        return value


class LoginRequest(BaseModel):
    email: EmailStr
    password: str


class RegisterResponse(BaseModel):
    uuid: uuid.UUID
    email: str
    role: str


class TokenResponse(BaseModel):
    token_type: str = "bearer"


class MeResponse(BaseModel):
    uuid: uuid.UUID
    email: str
    role: str
