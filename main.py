#pip install fastapi
#pip install uvicorn
#uvicorn main:app --reload
#http://127.0.0.1:8000/docs#/default/

from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List, Optional

import database
import models
import schemas


app = FastAPI()


# Create database tables
models.Base.metadata.create_all(bind=database.engine)


# GET all users
@app.get("/users", response_model=List[schemas.People])
def get_users(db: Session = Depends(database.get_db)):

    users = db.query(models.People).all()

    return users


# GET user by ID
@app.get("/users/{user_id}", response_model=schemas.People)
def get_user(
    user_id: int,
    db: Session = Depends(database.get_db)
):

    user = db.query(models.People).filter(
        models.People.id == user_id
    ).first()

    if not user:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    return user


# ADD new user
@app.post("/users/add", response_model=schemas.People)
def add_user(
    newPerson: schemas.PersonCreate,
    db: Session = Depends(database.get_db)
):

    # Check if post exists
    post = db.query(models.Post).filter(
        models.Post.id == newPerson.post_id
    ).first()

    if not post:
        raise HTTPException(
            status_code=404,
            detail="Post not found"
        )

    # Create new user
    new_user = models.People(
        name=newPerson.name,
        age=newPerson.age,
        city=newPerson.city,
        post_id=newPerson.post_id
    )

    # Save user in database
    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return new_user


# SEARCH user by ID
@app.get("/search")
def search_user(
    user_id: Optional[int] = None,
    db: Session = Depends(database.get_db)
):

    if user_id is None:
        return {"data": None}

    user = db.query(models.People).filter(
        models.People.id == user_id
    ).first()

    if not user:
        return {"data": None}

    return {
        "data": user
    }


# DELETE user by ID
@app.delete("/users/{user_id}")
def delete_user(
    user_id: int,
    db: Session = Depends(database.get_db)
):

    user = db.query(models.People).filter(
        models.People.id == user_id
    ).first()

    if not user:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    db.delete(user)
    db.commit()

    return {"message": "User deleted successfully"}
