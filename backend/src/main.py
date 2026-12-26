from fastapi import FastAPI
from src.app.core.db_connection import engine
from src.app.models.base import Base
from src.app.router.auth import router as auth_router
from src.app.router.user import router as user_router
from src.app.router.creator import router as creator_router
from src.app.router.songs import router as song_router


app = FastAPI()
Base.metadata.create_all(bind=engine)
app.include_router(auth_router, prefix= "/auth", tags=["auth"])
app.include_router(user_router, prefix= "/user", tags=["user"])
app.include_router(creator_router, prefix= "/creator", tags=["creator"])
app.include_router(song_router, prefix= "/song", tags=["song"])

@app.get("/health")
async def health():
    return {
        "message" : "OK" 
    }