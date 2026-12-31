from pydantic import BaseModel, ConfigDict


class SUserAuth(BaseModel):
    name: str
    password: str


class UserBase(BaseModel):
    name: str


class UserRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    name: str
    reviews: int