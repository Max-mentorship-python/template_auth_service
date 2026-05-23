import redis.asyncio as aioredis
from sqlalchemy.ext.asyncio import AsyncSession

from app.repositories.role_repository import RoleRepository
from app.repositories.user_repository import UserRepository
from app.schemas.auth import MeResponse, RegisterResponse
from app.services.token_service import TokenService


class AuthService:
    """
    Бизнес-логика аутентификации.

    Оркестрирует работу UserRepository, RoleRepository и TokenService.
    """

    def __init__(self, session: AsyncSession, redis: aioredis.Redis) -> None:
        self.user_repo = UserRepository(session)
        self.role_repo = RoleRepository(session)
        self.token_service = TokenService(redis)

    async def register(self, email: str, password: str) -> RegisterResponse:
        """
        Регистрирует нового пользователя.

        Шаги:
          1. Проверить, что пользователь с таким email не существует
            - если существует: raise HTTPException(409, "user already exists")
          2. Проверить надёжность пароля (минимальная длина, символы и т.д.)
            - если слабый: raise HTTPException(400, "password is too weak")
          3. Получить роль по умолчанию ("user") через role_repo
          4. Захешировать пароль (passlib: pwd_context.hash(password))
          5. Создать пользователя через user_repo.create(...)
          6. Вернуть RegisterResponse(uuid=..., email=..., role=...)
        """
        # TODO: реализовать логику регистрации
        raise NotImplementedError

    async def login(self, email: str, password: str) -> tuple[str, str]:
        """
        Аутентифицирует пользователя и выдаёт пару токенов.

        Шаги:
          1. Найти пользователя по email
            - если не найден: raise HTTPException(401, "invalid credentials")
          2. Проверить пароль (passlib: pwd_context.verify(password, user.password_hash))
             - если неверный: raise HTTPException(401, "invalid credentials")
          3. Создать access_token и refresh_token через token_service
          4. Сохранить refresh_token в Redis через token_service.save_refresh_token(...)
          5. Вернуть (access_token, refresh_token)
        """
        # TODO: реализовать логику входа
        raise NotImplementedError

    async def refresh(self, refresh_token: str) -> tuple[str, str]:
        """
        Обновляет пару токенов по refresh token.

        Шаги:
          1. Декодировать refresh_token через token_service.decode_token(...)
             - при ошибке: raise HTTPException(401, "refresh token expired or invalid")
          2. Убедиться, что payload["type"] == "refresh"
          3. Проверить наличие токена в Redis через token_service.validate_refresh_token_in_redis(...)
             - если не найден: raise HTTPException(401, "refresh token expired or invalid")
          4. Удалить старый refresh_token из Redis (token_service.delete_refresh_token)
          5. Создать новую пару токенов
          6. Сохранить новый refresh_token в Redis
          7. Вернуть (new_access_token, new_refresh_token)
        """
        # TODO: реализовать обновление токенов
        raise NotImplementedError

    async def get_current_user(self, access_token: str) -> MeResponse:
        """
        Возвращает данные авторизованного пользователя по access token.

        Шаги:
          1. Декодировать access_token через token_service.decode_token(...)
             - при ошибке: raise HTTPException(401, "invalid or expired access token")
          2. Убедиться, что payload["type"] == "access"
          3. Получить пользователя по uuid из payload через user_repo.get_by_uuid(...)
             - если не найден: raise HTTPException(401, "invalid or expired access token")
          4. Вернуть MeResponse(uuid=..., email=..., role=...)
        """
        # TODO: реализовать получение текущего пользователя
        raise NotImplementedError
