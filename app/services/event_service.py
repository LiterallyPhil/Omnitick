import uuid
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models import Event
from app.schemas import EventResponse, EVENT_NOT_FOUND
from app.utils.exceptions import EventNotFoundError


async def get_event(db: AsyncSession, event_id: uuid.UUID) -> EventResponse:
    result = await db.execute(select(Event).where(Event.id == event_id))
    event = result.scalar_one_or_none()

    if not event:
        raise EventNotFoundError("Event not found")

    return EventResponse.model_validate(event)


async def list_events(db: AsyncSession) -> list[EventResponse]:
    result = await db.execute(select(Event))
    events = result.scalars().all()
    return [EventResponse.model_validate(e) for e in events]
