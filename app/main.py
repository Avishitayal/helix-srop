from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.core.config import settings
from app.core.database import engine
from app.core.database import Base

from app.api.routes.session_routes import (
    router as session_router,
)

from app.api.routes.trace_routes import (
    router as trace_router,
)

from app.api.routes.chat_routes import (
    router as chat_router,
)

import app.db.models


@asynccontextmanager
async def lifespan(app: FastAPI):

    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

    yield


app = FastAPI(
    title=settings.APP_NAME,
    lifespan=lifespan,
)

app.include_router(session_router)
app.include_router(trace_router)
app.include_router(chat_router)


@app.get("/healthz")
async def health_check():

    return {
        "status": "healthy",
    }