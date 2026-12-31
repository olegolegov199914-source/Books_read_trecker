from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.books.models import Book


class BookDAO:
    @classmethod
    async def add(cls, session: AsyncSession, **values) -> Book:
        obj = Book(**values)
        session.add(obj)
        await session.flush()
        return obj

    @classmethod
    async def get_one_or_none(
        cls, session: AsyncSession, **filter_by
    ) -> Book | None:
        stmt = select(Book).filter_by(**filter_by)
        return (await session.execute(stmt)).scalar_one_or_none()

    @classmethod
    async def get_all(cls, session: AsyncSession) -> list[Book]:
        stmt = select(Book)
        return list((await session.execute(stmt)).scalars().all())