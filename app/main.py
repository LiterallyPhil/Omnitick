from fastapi import FastAPI

from app.api.router import api_router
from app.core.config import settings
from app.core.database import engine
from app.core.database import Base

app = FastAPI(
    title="Omnitick API",
    version=settings.API_VERSION,
    description="Event Booking Management API",
)

# Create tables automatically on startup
@app.on_event("startup")
async def startup():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

app.include_router(api_router)


@app.get("/")
async def root():
    return {"message": "Welcome to Omnitick API", "version": settings.API_VERSION}
