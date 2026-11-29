"""Posts API stored in a database.

Table model:

    class ItemRow(Base):
        __tablename__ = "items"
        id: Mapped[int] = mapped_column(primary_key=True)
        name: Mapped[str]                                   # required column
        added: Mapped[datetime] = mapped_column(server_default=func.now())

Session in a route:

    @app.get("/items/{item_id}")
    def get_item(item_id: int, db: Session = Depends(get_db)):
        item = db.get(ItemRow, item_id)                     # None if missing

    db.scalars(select(ItemRow).order_by(ItemRow.id)).all()  # many rows
    db.scalars(select(ItemRow).order_by(ItemRow.id.desc())).first()
    db.add(item); db.commit(); db.refresh(item)             # insert
    item.name = "new"; db.commit()                          # update
    db.delete(item); db.commit()                            # delete

Return rows through a schema:

    class ItemOut(BaseModel):
        model_config = ConfigDict(from_attributes=True)     # read object attributes
        id: int
        name: str

    @app.get("/items", response_model=list[ItemOut])
"""

from datetime import datetime

from fastapi import Depends, FastAPI, HTTPException, Response
from pydantic import BaseModel, ConfigDict
from sqlalchemy import func, select
from sqlalchemy.orm import Mapped, Session, mapped_column

from database import Base, engine, get_db


class PostRow(Base):
    __tablename__ = "posts"

    id: Mapped[int] = mapped_column(primary_key=True)
    title: Mapped[str]
    content: Mapped[str]
    published: Mapped[bool] = mapped_column(default=True)
    created_at: Mapped[datetime] = mapped_column(server_default=func.now())


Base.metadata.create_all(engine)
app = FastAPI()


class Post(BaseModel):
    title: str
    content: str
    published: bool = True


class PostOut(Post):
    model_config = ConfigDict(from_attributes=True)

    id: int
    created_at: datetime


def find(db: Session, post_id: int) -> PostRow:
    row = db.get(PostRow, post_id)
    if row is None:
        raise HTTPException(status_code=404, detail="Post not found")
    return row


@app.get("/")
def root():
    return {"message": "Hello"}


@app.get("/posts", response_model=list[PostOut])
def list_posts(db: Session = Depends(get_db)):
    return db.scalars(select(PostRow).order_by(PostRow.id)).all()


@app.post("/posts", status_code=201, response_model=PostOut)
def create_post(post: Post, db: Session = Depends(get_db)):
    row = PostRow(**post.model_dump())
    db.add(row)
    db.commit()
    db.refresh(row)
    return row


@app.get("/posts/latest", response_model=PostOut)
def latest_post(db: Session = Depends(get_db)):
    row = db.scalars(select(PostRow).order_by(PostRow.id.desc())).first()
    if row is None:
        raise HTTPException(status_code=404, detail="No posts yet")
    return row


@app.get("/posts/{post_id}", response_model=PostOut)
def get_post(post_id: int, db: Session = Depends(get_db)):
    return find(db, post_id)


@app.put("/posts/{post_id}", response_model=PostOut)
def update_post(post_id: int, post: Post, db: Session = Depends(get_db)):
    row = find(db, post_id)
    for field, value in post.model_dump().items():
        setattr(row, field, value)
    db.commit()
    db.refresh(row)
    return row


@app.delete("/posts/{post_id}", status_code=204)
def delete_post(post_id: int, db: Session = Depends(get_db)):
    db.delete(find(db, post_id))
    db.commit()
    return Response(status_code=204)