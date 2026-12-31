from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.authors.dao import AuthorDAO
from app.authors.shemas import AuthorCreate, AuthorRead
from app.database import get_async_session

router = APIRouter(prefix="/authors", tags=["Authors"])

@router.post("", response_model=AuthorRead, status_code=201)
async def create_author(
    payload: AuthorCreate,
    session: AsyncSession = Depends(get_async_session),
):
    author = await AuthorDAO.add(session, **payload.model_dump())
    await session.commit()
    await session.refresh(author)
    return author


@router.get("", response_model=list[AuthorRead])
async def list_authors(
    session: AsyncSession = Depends(get_async_session),
):
    return await AuthorDAO.get_all(session)