#pip install fastapi
#pip install uvicorn
#uvicorn main:app --reload
from typing import Optional
from fastapi import FastAPI

app = FastAPI()

# Fake database
users_db = [
    {"id": 1, "name": "Ahmed", "age": 25, "city": "Berlin"},
    {"id": 2, "name": "John", "age": 30, "city": "London"},
    {"id": 3, "name": "David", "age": 22, "city": "Paris"},
    {"id": 4, "name": "Ali", "age": 28, "city": "Hannover"},
    {"id": 5, "name": "Mike", "age": 35, "city": "Munich"}
]

@app.get("/users")
def get_users() -> list[dict]:
    return users_db


@app.get("/users/{user_id}")
async def get_user(user_id: int) -> dict:
    for user in users_db:
        if user["id"] == user_id:
            return user

    return {"error": "User not found"}


@app.get("/search")
async def get(user_id: Optional[int] = None) -> dict:
    for user in users_db:
        if user["id"] == user_id:
            return user

    return {"error": "User not found"}