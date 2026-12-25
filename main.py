#pip install fastapi
#pip install uvicorn
#uvicorn main:app --reload
#http://127.0.0.1:8000/docs#/default/
from http.client import HTTPException
from typing import Optional, List, Dict, Annotated
from fastapi import FastAPI, Query
from fastapi.params import Path
from pydantic import BaseModel

app = FastAPI()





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

class PersonCreate(BaseModel):
    name: str
    age: int
    city: str
    post_id: int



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



@app.post("/users/add")
async def add_user(newPerson: PersonCreate) -> People:
      post = next((post for post in posts if post['id'] == newPerson.post_id), None)

      if not post:
          raise HTTPException(status_code=400, detail="User not found")

      new_person_id = len(users_db) + 1

      newGuy = {'id': new_person_id, 'name': newPerson.name, 'age': newPerson.age, "city": newPerson.city, "post": post}
      users_db.append(newGuy)

      return People(**newGuy)


@app.get("/users")
def get_users() -> List[People]:
    return [People(**person) for person in users_db]


@app.get("/users/{user_id}")
async def get_user(user_id: Annotated[int, Path(..., title="There is person id", ge=1, lt=100)]) -> People:

    for user in users_db:
        if user["id"] == user_id:
            return People(**user)

    return {"error": "User not found"}


@app.get("/search")
async def get(
    user_id: Annotated[
        Optional[int],
        Query(description="Search user by ID")
    ] = None
) -> Dict[str, Optional[People]]:

    for user in users_db:
        if user["id"] == user_id:
            return {"data": People(**user)}

    return {"data": None}