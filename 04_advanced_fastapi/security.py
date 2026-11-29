"""Password hashing and JWT.

    hasher = PasswordHash.recommended()
    hasher.hash("secret")                 # store this, never the password
    hasher.verify("secret", stored)       # True or False

    expires = datetime.now(timezone.utc) + timedelta(minutes=30)
    token = jwt.encode({"sub": "1", "exp": expires}, key, algorithm="HS256")
    jwt.decode(token, key, algorithms=["HS256"])   # raises jwt.InvalidTokenError

"sub" must be a string. Always pass `algorithms` when decoding.
"""

from datetime import datetime, timedelta, timezone

import jwt
from fastapi import Depends, HTTPException
from fastapi.security import OAuth2PasswordBearer
from pwdlib import PasswordHash
from sqlalchemy.orm import Session

from config import settings
from database import get_db
from models import UserRow

ALGORITHM = "HS256"
hasher = PasswordHash.recommended()
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="login")  # reads "Authorization: Bearer ..."


def hash_password(password: str) -> str:
    return hasher.hash(password)


def verify_password(password: str, password_hash: str) -> bool:
    return hasher.verify(password, password_hash)


def create_token(user_id: int) -> str:
    """JWT with "sub" (user id as text) and "exp"."""
    expires = datetime.now(timezone.utc) + timedelta(minutes=settings.token_minutes)
    return jwt.encode({"sub": str(user_id), "exp": expires}, settings.secret_key, algorithm=ALGORITHM)


def get_current_user(
    token: str = Depends(oauth2_scheme), db: Session = Depends(get_db)
) -> UserRow:
    """Return the user named in the token. 401 if the token is bad or the user is gone."""
    unauthorized = HTTPException(401, "Invalid token", headers={"WWW-Authenticate": "Bearer"})
    try:
        # checks signature and expiry
        payload = jwt.decode(
            token,
            settings.secret_key,
            algorithms=[ALGORITHM],
            options={"require": ["exp", "sub"]},
        )
        user_id = int(payload["sub"])
    except (jwt.InvalidTokenError, ValueError):
        raise unauthorized
    user = db.get(UserRow, user_id)
    if user is None:
        raise unauthorized
    return user
