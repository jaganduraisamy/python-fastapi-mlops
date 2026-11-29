"""Register and read users.

Email is checked before insert; the unique column catches two registrations racing.
"""

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from database import get_db
from models import UserRow
from schemas import UserIn, UserOut
from security import hash_password

router = APIRouter(prefix="/users", tags=["users"])


@router.post("", status_code=201, response_model=UserOut)
def register(user: UserIn, db: Session = Depends(get_db)):
    taken = HTTPException(409, "Email already registered")
    if db.scalars(select(UserRow).where(UserRow.email == user.email)).first():
        raise taken
    row = UserRow(email=user.email, password_hash=hash_password(user.password))
    db.add(row)
    try:
        db.commit()
    except IntegrityError:  # same email registered between the check and the commit
        raise taken
    db.refresh(row)
    return row


@router.get("/{user_id}", response_model=UserOut)
def get_user(user_id: int, db: Session = Depends(get_db)):
    row = db.get(UserRow, user_id)
    if row is None:
        raise HTTPException(404, "User not found")
    return row
