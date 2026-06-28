from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.db.session import init_db

# Import models so SQLModel.metadata picks them up before create_all
import app.models.user  # noqa: F401

from app.api.routers import auth, users


@asynccontextmanager
async def lifespan(app: FastAPI):
    await init_db()
    yield


app = FastAPI(title="IndutriX API", version="0.1.0", lifespan=lifespan)

app.include_router(auth.router)
app.include_router(users.router)


@app.get("/health", tags=["health"])
async def health() -> dict:
    return {"status": "ok"}
