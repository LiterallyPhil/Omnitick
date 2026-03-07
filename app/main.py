from fastapi import FastAPI

from app.api.router import api_router
from app.core.config import settings

# pseudo logic
On application startup:
    import database Base metadata
    create all tables in PostgreSQL
app = FastAPI(
    title="Omnitick API",
    version=settings.API_VERSION,
    description="Event Booking Management API",
)

app.include_router(api_router)


@app.get("/")
async def root():
    return {"message": "Welcome to Omnitick API", "version": settings.API_VERSION}
