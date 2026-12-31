from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession

from app.books.dao import BookDAO
from app.books.shemas import BookCreate, BookRead
from app.database import get_async_session

router = APIRouter(prefix="/books", tags=["Books"])

@router.post("", response_model=BookRead, status_code=201)
async def create_book(
    payload: BookCreate,
    session: AsyncSession = Depends(get_async_session),
):
    book = await BookDAO.add(session, **payload.model_dump())
    await session.commit()
    await session.refresh(book)
    return book


@router.get("", response_model=list[BookRead])
async def list_books(
    session: AsyncSession = Depends(get_async_session),
):
    return await BookDAO.get_all(session)


@router.get("/{book_id}", response_model=BookRead)
async def get_book(
    book_id: int,
    session: AsyncSession = Depends(get_async_session),
):
    book = await BookDAO.get_one_or_none(session, id=book_id)
    if not book:
        raise HTTPException(404, "Book not found")
    return book