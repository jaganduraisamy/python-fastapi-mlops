"""Request and response shapes. The output model decides what leaves the server.

    from pydantic import BaseModel, ConfigDict, EmailStr, Field

    email: EmailStr
    password: str = Field(min_length=8)
    model_config = ConfigDict(from_attributes=True)
"""

from datetime import datetime

from pydantic import BaseModel, ConfigDict, EmailStr, Field


class UserIn(BaseModel):
    email: EmailStr
    password: str = Field(min_length=8)


class UserOut(BaseModel):
    # no password field, so it can never leak into a response
    model_config = ConfigDict(from_attributes=True)

    id: int
    email: EmailStr
    created_at: datetime


class PostIn(BaseModel):
    # no owner_id: the server takes it from the token
    title: str
    content: str
    published: bool = True


class PostOut(PostIn):
    model_config = ConfigDict(from_attributes=True)

    id: int
    created_at: datetime
    owner_id: int


class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"
