from datetime import datetime
from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel, ConfigDict, EmailStr, Field, field_validator

from app.api.dependencies import get_auth, get_current_user
from app.application.auth import AuthService, EmailTaken, InvalidCredentials
from app.domain.entities import User

router = APIRouter(prefix="/auth", tags=["auth"])


class LoginRequest(BaseModel):
    email: EmailStr
    password: str = Field(max_length=1024)

    @field_validator("email")
    @classmethod
    def normalize_email(cls, value: str) -> str:
        return value.lower()


class RegisterRequest(LoginRequest):
    full_name: str = Field(min_length=1, max_length=255)
    password: str = Field(min_length=8, max_length=1024)

    @field_validator("full_name", mode="before")
    @classmethod
    def trim_name(cls, value):
        return value.strip() if isinstance(value, str) else value


class UserResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: UUID
    email: EmailStr
    full_name: str
    avatar_url: str | None
    is_active: bool
    created_at: datetime


class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"


@router.post("/register", status_code=201)
async def register(payload: RegisterRequest, auth: AuthService = Depends(get_auth)) -> UserResponse:
    try:
        user = await auth.register(payload.email, payload.full_name, payload.password)
    except EmailTaken:
        raise HTTPException(409, "Email is already registered") from None
    return UserResponse.model_validate(user)


@router.post("/login")
async def login(payload: LoginRequest, auth: AuthService = Depends(get_auth)) -> TokenResponse:
    try:
        token = await auth.login(payload.email, payload.password)
    except InvalidCredentials:
        raise HTTPException(401, "Incorrect email or password",
                            headers={"WWW-Authenticate": "Bearer"}) from None
    return TokenResponse(access_token=token)


@router.get("/me")
async def me(current_user: User = Depends(get_current_user)) -> UserResponse:
    return UserResponse.model_validate(current_user)
