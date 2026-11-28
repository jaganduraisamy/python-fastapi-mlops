"""Posts API held in memory. Steps are in README.md.

    @app.get("/items/{item_id}")
    def get_item(item_id: int):          # "abc" is rejected with 422
        raise HTTPException(status_code=404, detail="Not found")

    class Item(BaseModel):               # request body schema
        name: str
        price: float = 0

    @app.post("/items", status_code=201)
    def create_item(item: Item):
        return item.model_dump()         # model to dict
"""

from itertools import count

from fastapi import FastAPI, HTTPException, Response
from pydantic import BaseModel

app = FastAPI()

# ponytail: in-memory store, lost on restart; a database replaces it in stage 03
posts: dict[int, dict] = {}

ids = count(1)  # 1, 2, 3, ... never repeats, even after a delete


class Post(BaseModel):
    """Fields: title (str), content (str), published (bool, default True)."""

    title: str
    content: str
    published: bool = True


def find(post_id: int) -> dict:
    if post_id not in posts:
        raise HTTPException(status_code=404, detail="Post not found")
    return posts[post_id]


@app.get("/")
def root():
    return {"message": "Hello"}


@app.get("/posts")
def list_posts():
    return list(posts.values())


@app.post("/posts", status_code=201)
def create_post(post: Post):
    new = {"id": next(ids), **post.model_dump()}
    posts[new["id"]] = new
    return new


@app.get("/posts/latest")
def latest_post():
    if not posts:
        raise HTTPException(status_code=404, detail="No posts yet")
    return posts[max(posts)]


@app.get("/posts/{post_id}")
def get_post(post_id: int):
    return find(post_id)


@app.put("/posts/{post_id}")
def update_post(post_id: int, post: Post):
    find(post_id)
    posts[post_id] = {"id": post_id, **post.model_dump()}
    return posts[post_id]


@app.delete("/posts/{post_id}", status_code=204)
def delete_post(post_id: int):
    find(post_id)
    del posts[post_id]
    return Response(status_code=204)