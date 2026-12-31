from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession

from app.books.dao import BookDAO
from app.database import get_async_session
from app.reviews.dao import ReviewDAO
from app.reviews.shemas import ReviewCreate, ReviewRead
from app.users.dependencies import get_current_user
from app.users.models import User

router = APIRouter(prefix="/reviews", tags=["Reviews"])


@router.post("", response_model=ReviewRead, status_code=201)
async def create_review(
    payload: ReviewCreate,
    session: AsyncSession = Depends(get_async_session),
    current_user: User = Depends(get_current_user),
):
    book = await BookDAO.get_one_or_none(session, id=payload.book_id)
    if not book:
        raise HTTPException(404, "Book not found")

    review = await ReviewDAO.add_with_counter(
        session,
        book_id=payload.book_id,
        user_id=current_user.id,
        review=payload.review,
        stars=payload.stars,
    )
    await session.commit()
    await session.refresh(review)
    return review
