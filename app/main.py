from fastapi import FastAPI
from fastapi_swagger import patch_fastapi

from app.reviews.router import router as reviews_router
from app.users.router import router as  users_router
from app.books.router import router as books_router
from app.authors.router import router as authors_router
from app.logger import setup_logging

from app.authors.models import Author
from app.books.models import Book    
from app.users.models import User    
from app.reviews.models import Review

setup_logging()

app = FastAPI(
    title="Book Tracker API",
    description="Трекер прочитанных книг с отзывами",
    version="0.1.0",
    docs_url=None,                     
    swagger_ui_oauth2_redirect_url=None
)

patch_fastapi(app)

app.include_router(reviews_router)
app.include_router(authors_router)
app.include_router(books_router)
app.include_router(users_router)

@app.get("/health")
async def health():
    return {"status": "ok"}