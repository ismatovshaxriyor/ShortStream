from fastapi import FastAPI
from routers import posts, reels
from utils.config import DATABASE_URL
from tortoise import Tortoise
from contextlib import asynccontextmanager

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup (oldingi @app.on_event("startup"))
    await Tortoise.init(
        db_url=DATABASE_URL,
        modules={"models": ["database.models"]},
    )
    await Tortoise.generate_schemas()
    print("Database connected ✅")

    yield  # shu joyda app ishlaydi

    # Shutdown (oldingi @app.on_event("shutdown"))
    await Tortoise.close_connections()
    print("Database disconnected ✅")

app = FastAPI(lifespan=lifespan)

app.include_router(posts.router)
app.include_router(reels.router)


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, port=8000)