from sqlalchemy.ext.asyncio import AsyncSession

from app.models.role import Role


class RoleRepository:
    def __init__(self, session: AsyncSession) -> None:
        self.session = session

    async def get_by_name(self, name: str) -> Role | None:
        """Возвращает роль по названию или None, если роль не найдена."""
        # TODO: реализовать запрос к БД
        raise NotImplementedError

    async def get_default_role(self) -> Role | None:
        """Возвращает роль 'user' — роль по умолчанию при регистрации."""
        # TODO: использовать get_by_name("user")
        raise NotImplementedError
