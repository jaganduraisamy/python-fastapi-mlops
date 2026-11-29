"""Posts CRUD. Reading is public; writing needs a token and ownership.

    def list_posts(limit: int = Query(10, ge=1, le=100), skip: int = Query(0, ge=0), search: str = ""):
        select(PostRow).where(PostRow.title.contains(search)).order_by(PostRow.id).limit(limit).offset(skip)

    def create(post: PostIn, user: UserRow = Depends(get_current_user)):
        PostRow(**post.model_dump(), owner_id=user.id)

Never take owner_id from the request body.
"""

from fastapi import APIRouter, Depends, HTTPException, Query, Response
from sqlalchemy import select
from sqlalchemy.orm import Session

from database import get_db
from models import PostRow, UserRow
from schemas import PostIn, PostOut
from security import get_current_user

router = APIRouter(prefix="/posts", tags=["posts"])


def find(db: Session, post_id: int) -> PostRow:
    row = db.get(PostRow, post_id)
    if row is None:
        raise HTTPException(404, "Post not found")
    return row


def find_own(db: Session, post_id: int, user: UserRow) -> PostRow:
    row = find(db, post_id)
    if row.owner_id != user.id:
        raise HTTPException(403, "Not your post")
    return row


@router.get("", response_model=list[PostOut])
def list_posts(
    limit: int = Query(10, ge=1, le=100),
    skip: int = Query(0, ge=0),
    search: str = "",
    db: Session = Depends(get_db),
):
    query = (
        select(PostRow)
        .where(PostRow.title.contains(search, autoescape=True))
        .order_by(PostRow.id)
        .limit(limit)
        .offset(skip)
    )
    return db.scalars(query).all()


@router.get("/{post_id}", response_model=PostOut)
def get_post(post_id: int, db: Session = Depends(get_db)):
    return find(db, post_id)


@router.post("", status_code=201, response_model=PostOut)
def create_post(
    post: PostIn,
    db: Session = Depends(get_db),
    user: UserRow = Depends(get_current_user),
):
    row = PostRow(**post.model_dump(), owner_id=user.id)
    db.add(row)
    db.commit()
    db.refresh(row)
    return row


@router.put("/{post_id}", response_model=PostOut)
def update_post(
    post_id: int,
    post: PostIn,
    db: Session = Depends(get_db),
    user: UserRow = Depends(get_current_user),
):
    row = find_own(db, post_id, user)
    for field, value in post.model_dump().items():
        setattr(row, field, value)
    db.commit()
    db.refresh(row)
    return row


@router.delete("/{post_id}", status_code=204)
def delete_post(
    post_id: int,
    db: Session = Depends(get_db),
    user: UserRow = Depends(get_current_user),
):
    db.delete(find_own(db, post_id, user))
    db.commit()
    return Response(status_code=204)
