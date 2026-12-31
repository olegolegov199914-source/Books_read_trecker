from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.users.models import User

class UserDAO:
    @classmethod
    async def add(cls, session: AsyncSession, **values) -> User:
        obj = User(**values)
        session.add(obj)
        await session.flush()
        return obj

    @classmethod
    async def get_one_or_none(
        cls, session: AsyncSession, **filter_by
    ) -> User | None:
        stmt = select(User).filter_by(**filter_by)
        return (await session.execute(stmt)).scalar_one_or_none()

    @classmethod
    async def get_all(cls, session: AsyncSession) -> list[User]:
        stmt = select(User)
        return list((await session.execute(stmt)).scalars().all())