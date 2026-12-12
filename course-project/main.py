from fastapi import FastAPI, Body
from pydantic import BaseModel
from typing import Optional

app = FastAPI()


class Post(BaseModel):
    title: str
    content: str
    published: bool = True
    rating: Optional[int] = None



@app.get("/")
def get_user():
    return {"message": "Welcome to my API."}

@app.get("/posts")
def get_posts():
    return {"data": "This is your post"}

@app.post("/createposts")
def create_posts(post: Post):
    print(post)
    print(post.model_dump())
    return {"data": post}