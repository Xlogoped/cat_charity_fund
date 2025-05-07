from typing import Optional

from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from app.crud.base import CRUDBase
from app.models import CharityProject, Donation


class CRUDCharityProject(CRUDBase):
    """
    Расширенный CRUD-класс для модели CharityProject с
    дополнительными методами,
    специфичными для проекта благотворительности.

    Наследует универсальные CRUD-операции из CRUDBase и добавляет
    метод получения ID по названию проекта.
    """
    async def get_id_by_name(
        self, name: str, session: AsyncSession
    ) -> Optional[int]:
        """
        Получить идентификатор проекта по его имени.
        name (str): Название проекта.
        session (AsyncSession): Асинхронная сессия SQLAlchemy.

        Return:
            Optional[int]: ID проекта, если найден, иначе None.
        """
        charity_id = await session.execute(
            select(CharityProject.id).where(CharityProject.name == name)
        )
        return charity_id.scalars().first()


charity_project_crud = CRUDCharityProject(
    model=CharityProject, outer_model=Donation
)  # Экземпляр CRUDCharityProject для работы с моделью CharityProject и
# распределением пожертвований (Donation).
