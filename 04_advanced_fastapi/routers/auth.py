"""Login: exchange email and password for a token.

    from fastapi.security import OAuth2PasswordRequestForm

    def login(form: OAuth2PasswordRequestForm = Depends()):
        form.username, form.password

Give the same 401 for unknown email and wrong password, so nobody can probe for emails.
"""

from fastapi import APIRouter, Depends, HTTPException
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy import select
from sqlalchemy.orm import Session

from database import get_db
from models import UserRow
from schemas import Token
from security import create_token, verify_password

router = APIRouter(tags=["auth"])


@router.post("/login", response_model=Token)
def login(form: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
    user = db.scalars(select(UserRow).where(UserRow.email == form.username)).first()
    # same message for both cases, so nobody can probe for registered emails
    if user is None or not verify_password(form.password, user.password_hash):
        raise HTTPException(401, "Wrong email or password", headers={"WWW-Authenticate": "Bearer"})
    return Token(access_token=create_token(user.id))
