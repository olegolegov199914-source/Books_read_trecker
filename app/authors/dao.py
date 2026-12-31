from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.authors.models import Author

class AuthorDAO:
    @classmethod
    async def add(cls, session: AsyncSession, **values) -> Author:
        obj = Author(**values)
        session.add(obj)
        await session.flush()
        return obj

    @classmethod
    async def get_one_or_none(
        cls, session: AsyncSession, **filter_by
    ) -> Author | None:
        stmt = select(Author).filter_by(**filter_by)
        return (await session.execute(stmt)).scalar_one_or_none()

    @classmethod
    async def get_all(cls, session: AsyncSession) -> list[Author]:
        stmt = select(Author)
        return list((await session.execute(stmt)).scalars().all())