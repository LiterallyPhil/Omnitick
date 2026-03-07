from pydantic import BaseModel
from datetime import datetime
import uuid


class EventResponse(BaseModel):
    id: uuid.UUID
    title: str
    venue: str
    starts_at: datetime
    total_capacity: int
    remaining_capacity: int

    class Config:
        from_attributes = True
