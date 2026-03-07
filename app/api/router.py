from fastapi import APIRouter

from app.api.routes import bookings, events, health

api_router = APIRouter()

api_router.include_router(health.router)
api_router.include_router(bookings.router)
api_router.include_router(events.router)
