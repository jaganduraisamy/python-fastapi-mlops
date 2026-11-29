from contextlib import asynccontextmanager

from fastapi import FastAPI

import models  # noqa: F401  registers the tables on Base
from database import Base, engine
from routers import auth, posts, users


@asynccontextmanager
async def lifespan(app: FastAPI):
    Base.metadata.create_all(engine)  # runs once at server start, not on import
    yield


app = FastAPI(lifespan=lifespan)
app.include_router(auth.router)
app.include_router(users.router)
app.include_router(posts.router)
