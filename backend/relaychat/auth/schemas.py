import uuid

from pydantic import BaseModel, EmailStr, Field


class SignupIn(BaseModel):
    business_name: str = Field(min_length=2, max_length=200)
    email: EmailStr
    password: str = Field(min_length=10, max_length=200)


class LoginIn(BaseModel):
    tenant_slug: str
    email: EmailStr
    password: str


class TokenOut(BaseModel):
    access_token: str
    token_type: str = "bearer"
    tenant_slug: str


class MeOut(BaseModel):
    user_id: uuid.UUID
    email: str
    tenant_id: uuid.UUID
    tenant_name: str
    tenant_slug: str
    roles: list[str]
