#pip install fastapi
#pip install uvicorn
#uvicorn main:app --reload
#http://127.0.0.1:8000/docs#/default/

from typing import Optional, List, Dict
from fastapi import FastAPI
from pydantic import BaseModel


class Post(BaseModel):
    id: int
    title: str
    content: str


class People(BaseModel):
    id:int
    name: str
    age: int
    city: str
    post: Post


app = FastAPI()



posts = [
    {"id": 1, "title": "News", "content": "blalba"},
    {"id": 2, "title": "News2", "content": "blalba2"},
    {"id": 3, "title": "News3", "content": "blalba3"},
    {"id": 4, "title": "News4", "content": "blalba4"},
    {"id": 5, "title": "News5", "content": "blalba5"},
]
# Fake database
users_db = [
    {"id": 1, "name": "Ahmed", "age": 25, "city": "Berlin", "post": posts[0]},
    {"id": 2, "name": "John", "age": 30, "city": "London", "post": posts[1]},
    {"id": 3, "name": "David", "age": 22, "city": "Paris", "post": posts[2]},
    {"id": 4, "name": "Ali", "age": 28, "city": "Hannover", "post": posts[3]},
    {"id": 5, "name": "Mike", "age": 35, "city": "Munich", "post": posts[4]}
]



# @app.get("/users")
# def get_users() -> List[People]:
#     people_object = []
#
#     for person in users_db:
#         people_object.append(People(id=person["id"], name=person["name"], age=person["age"], city=person["city"]))
#
#     return people_object

@app.get("/users")
def get_users() -> List[People]:
    return [People(**person) for person in users_db]


@app.get("/users/{user_id}")
async def get_user(user_id: int) -> People:
    for user in users_db:
        if user["id"] == user_id:
            return People(**user)

    return {"error": "User not found"}


@app.get("/search")
async def get(user_id: Optional[int] = None) -> Dict[str, Optional[People]]:

    for user in users_db:
        if user["id"] == user_id:
            return {"data": People(**user)}

    return {"data": None}