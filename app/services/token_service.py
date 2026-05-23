import uuid

import redis.asyncio as aioredis

from app.config import settings


class TokenService:
    """
    Отвечает за создание, декодирование и хранение JWT-токенов.

    Access token  — короткоживущий (ACCESS_TOKEN_EXPIRE_MINUTES).
    Refresh token — долгоживущий  (REFRESH_TOKEN_EXPIRE_DAYS),
                    хранится в Redis с TTL, равным сроку жизни токена.
    """

    def __init__(self, redis: aioredis.Redis) -> None:
        self.redis = redis

    def create_access_token(self, user_uuid: uuid.UUID, role: str) -> str:
        """
        Создаёт подписанный access JWT.

        Payload должен содержать:
          - "sub"  : str(user_uuid)
          - "role" : role
          - "exp"  : datetime.utcnow() + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
          - "type" : "access"

        Библиотека: PyJWT (jwt.encode).
        Алгоритм и секрет берутся из settings.JWT_ALGORITHM / settings.JWT_SECRET_KEY.
        """
        # TODO: реализовать создание access token
        raise NotImplementedError

    def create_refresh_token(self, user_uuid: uuid.UUID) -> str:
        """
        Создаёт подписанный refresh JWT.

        Payload должен содержать:
          - "sub"  : str(user_uuid)
          - "exp"  : datetime.utcnow() + timedelta(days=REFRESH_TOKEN_EXPIRE_DAYS)
          - "type" : "refresh"
        """
        # TODO: реализовать создание refresh token
        raise NotImplementedError

    def decode_token(self, token: str) -> dict:
        """
        Декодирует JWT и возвращает payload.

        Бросает jwt.ExpiredSignatureError при истёкшем токене.
        Бросает jwt.InvalidTokenError при невалидной подписи или любой другой ошибке.
        """
        # TODO: реализовать декодирование через jwt.decode(...)
        raise NotImplementedError

    async def save_refresh_token(self, user_uuid: uuid.UUID, token: str) -> None:
        """
        Сохраняет refresh token в Redis.

        Ключ  : f"refresh:{user_uuid}"
        Значение: token
        TTL   : settings.REFRESH_TOKEN_EXPIRE_DAYS * 24 * 3600 секунд
        """
        # TODO: реализовать через self.redis.setex(...)
        raise NotImplementedError

    async def validate_refresh_token_in_redis(
        self, user_uuid: uuid.UUID, token: str
    ) -> bool:
        """
        Проверяет, что переданный refresh token совпадает с токеном в Redis.

        Возвращает True если совпадает, False — если не найден или не совпадает.
        """
        # TODO: реализовать через self.redis.get(f"refresh:{user_uuid}")
        raise NotImplementedError

    async def delete_refresh_token(self, user_uuid: uuid.UUID) -> None:
        """Удаляет refresh token из Redis (при ротации токенов)."""
        # TODO: реализовать через self.redis.delete(f"refresh:{user_uuid}")
        raise NotImplementedError
