from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.redis_client import close_redis, init_redis
from app.routers import auth


@asynccontextmanager
async def lifespan(app: FastAPI):
    await init_redis()
    yield
    await close_redis()


app = FastAPI(
    title="Auth Service",
    description="Микросервис аутентификации и авторизации пользователей.",
    version="0.1.0",
    lifespan=lifespan,
)

app.include_router(auth.router)


@app.get("/healthz", tags=["health"])
async def healthz():
    return {"status": "ok"}
