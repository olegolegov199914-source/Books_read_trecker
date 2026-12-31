from pydantic import BaseModel, ConfigDict

class AuthorBase(BaseModel):
    name: str
    last_name: str
    patronymic: str

class AuthorCreate(AuthorBase):
    pass

class AuthorRead(AuthorBase):
    model_config = ConfigDict(from_attributes=True)
    id: int