import uuid

import redis.asyncio as aioredis
from fastapi import APIRouter, Depends, Response, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.config import settings
from app.database import get_db
from app.dependencies.auth import get_access_token, get_refresh_token
from app.redis_client import get_redis

# TODO: раскомментировать после реализации сервиса
# from app.services.auth_service import AuthService
from app.schemas.auth import (
    LoginRequest,
    MeResponse,
    RegisterRequest,
    RegisterResponse,
    TokenResponse,
)

router = APIRouter(prefix="/auth", tags=["auth"])


@router.post(
    "/register",
    status_code=status.HTTP_201_CREATED,
    response_model=RegisterResponse,
)
async def register(
    body: RegisterRequest,
    db: AsyncSession = Depends(get_db),
    redis: aioredis.Redis = Depends(get_redis),
) -> RegisterResponse:
    # TODO: удалить заглушку и сделать нужные вызовы

    # --- STUB ---
    return RegisterResponse(
        uuid=uuid.uuid4(),
        email=body.email,
        role="user",
    )


@router.post(
    "/login",
    status_code=status.HTTP_201_CREATED,
    response_model=TokenResponse,
)
async def login(
    body: LoginRequest,
    response: Response,
    db: AsyncSession = Depends(get_db),
    redis: aioredis.Redis = Depends(get_redis),
) -> TokenResponse:
    # TODO: удалить заглушку и сделать нужные вызовы

    # --- STUB ---
    _set_auth_cookies(
        response,
        access_token="stub_access_token",
        refresh_token="stub_refresh_token",
    )
    return TokenResponse()


@router.post(
    "/refresh",
    status_code=status.HTTP_200_OK,
    response_model=TokenResponse,
)
async def refresh(
    response: Response,
    refresh_token: str = Depends(get_refresh_token),
    db: AsyncSession = Depends(get_db),
    redis: aioredis.Redis = Depends(get_redis),
) -> TokenResponse:
    # TODO: удалить заглушку и сделать нужные вызовы

    # --- STUB ---
    _set_auth_cookies(
        response,
        access_token="stub_new_access_token",
        refresh_token="stub_new_refresh_token",
    )
    return TokenResponse()


@router.post(
    "/me",
    status_code=status.HTTP_200_OK,
    response_model=MeResponse,
)
async def me(
    access_token: str = Depends(get_access_token),
    db: AsyncSession = Depends(get_db),
    redis: aioredis.Redis = Depends(get_redis),
) -> MeResponse:
    # TODO: удалить заглушку и сделать нужные вызовы
    # --- STUB ---
    return MeResponse(
        uuid=uuid.UUID("a1b2c3d4-1234-4abc-9def-1234567890ab"),
        email="stub@example.com",
        role="user",
    )


def _set_auth_cookies(
    response: Response, access_token: str, refresh_token: str
) -> None:
    """Устанавливает оба токена как HttpOnly Secure cookies."""
    response.set_cookie(
        key="access_token",
        value=access_token,
        httponly=True,
        secure=True,
        samesite="lax",
        max_age=settings.ACCESS_TOKEN_EXPIRE_MINUTES * 60,
    )
    response.set_cookie(
        key="refresh_token",
        value=refresh_token,
        httponly=True,
        secure=True,
        samesite="lax",
        max_age=settings.REFRESH_TOKEN_EXPIRE_DAYS * 24 * 3600,
    )
