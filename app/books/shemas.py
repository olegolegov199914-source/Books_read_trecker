from pydantic import BaseModel, ConfigDict, Field


class BookBase(BaseModel):
    title: str
    author_id: int
    year: int = Field(ge=0, le=2100)
    description: str | None = None


class BookCreate(BookBase):
    pass


class BookRead(BookBase):
    model_config = ConfigDict(from_attributes=True)
    id: int
