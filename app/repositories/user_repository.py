import uuid

from sqlalchemy.ext.asyncio import AsyncSession

from app.models.user import User


class UserRepository:
    def __init__(self, session: AsyncSession) -> None:
        self.session = session

    async def get_by_email(self, email: str) -> User | None:
        """Возвращает пользователя по email или None, если не найден."""
        # TODO: реализовать запрос к БД
        raise NotImplementedError

    async def get_by_uuid(self, user_uuid: uuid.UUID) -> User | None:
        """Возвращает пользователя по UUID или None, если не найден."""
        # TODO: реализовать запрос к БД
        raise NotImplementedError

    async def create(
        self,
        email: str,
        password_hash: str,
        role_id: int,
    ) -> User:
        """Создаёт нового пользователя и возвращает его."""
        # TODO: реализовать создание пользователя
        raise NotImplementedError
