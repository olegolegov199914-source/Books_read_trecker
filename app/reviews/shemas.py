from pydantic import BaseModel, ConfigDict, Field


class ReviewCreate(BaseModel):
    book_id: int
    review: str
    stars: int = Field(ge=1, le=5)


class ReviewRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    book_id: int
    user_id: int
    review: str
    stars: int