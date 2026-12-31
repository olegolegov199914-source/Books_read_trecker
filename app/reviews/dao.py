from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.reviews.models import Review
from app.users.models import User


class ReviewDAO:
    @classmethod
    async def add_with_counter(cls, session: AsyncSession, **values) -> Review:
        review = Review(**values)
        session.add(review)

        user = await session.get(User, values["user_id"])
        if user is not None:
            user.reviews = (user.reviews or 0) + 1

        await session.flush()
        return review

    @classmethod
    async def get_by_book(
        cls, session: AsyncSession, book_id: int
    ) -> list[Review]:
        stmt = select(Review).where(Review.book_id == book_id)
        return list((await session.execute(stmt)).scalars().all())