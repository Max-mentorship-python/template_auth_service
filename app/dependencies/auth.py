from fastapi import Cookie, HTTPException, status


async def get_access_token(
    access_token: str | None = Cookie(default=None),
) -> str:
    """Dependency: извлекает access_token из HttpOnly-cookie."""
    if not access_token:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="access token required",
        )
    return access_token


async def get_refresh_token(
    refresh_token: str | None = Cookie(default=None),
) -> str:
    """Dependency: извлекает refresh_token из HttpOnly-cookie."""
    if not refresh_token:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="refresh token required",
        )
    return refresh_token
