from pydantic import BaseModel, ConfigDict
from typing import Optional


class Post(BaseModel):
    id: int
    title: str
    content: str

    model_config = ConfigDict(from_attributes=True)


class People(BaseModel):
    id: int
    name: str
    age: int
    city: str
    post: Optional[Post] = None

    model_config = ConfigDict(from_attributes=True)


class PersonCreate(BaseModel):
    name: str
    age: int
    city: str
    post_id: int
