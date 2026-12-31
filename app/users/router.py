from fastapi import APIRouter, Depends, HTTPException, Response
from sqlalchemy.ext.asyncio import AsyncSession

from app.database import get_async_session
from app.users.auth import (
    authenticate_user,
    create_access_token,
    get_password_hash,
)
from app.users.dao import UserDAO
from app.users.dependencies import get_current_user
from app.users.models import User
from app.users.shemas import SUserAuth, UserRead

router = APIRouter(prefix="/auth", tags=["Auth & Users"])


@router.post("/register", response_model=UserRead, status_code=201)
async def register_user(
    user_data: SUserAuth,
    session: AsyncSession = Depends(get_async_session),
):
    existing = await UserDAO.get_one_or_none(session, name=user_data.name)
    if existing:
        raise HTTPException(status_code=409, detail="User already exists")

    user = await UserDAO.add(
        session,
        name=user_data.name,
        hashed_password=get_password_hash(user_data.password),
    )
    await session.commit()
    await session.refresh(user)
    return user


@router.post("/login")
async def login_user(
    response: Response,
    user_data: SUserAuth,
    session: AsyncSession = Depends(get_async_session),
):
    user = await authenticate_user(session, user_data.name, user_data.password)
    if not user:
        raise HTTPException(status_code=401, detail="Incorrect name or password")

    access_token = create_access_token({"sub": str(user.id)})
    response.set_cookie("access_token", access_token, httponly=True)
    return {"access_token": access_token, "token_type": "bearer"}


@router.post("/logout")
async def logout_user(response: Response):
    response.delete_cookie("access_token")
    return {"status": "ok"}


@router.get("/me", response_model=UserRead)
async def read_users_me(current_user: User = Depends(get_current_user)):
    return current_user