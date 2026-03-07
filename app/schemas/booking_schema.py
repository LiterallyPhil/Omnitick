from pydantic import BaseModel, Field, field_validator
import uuid


class BookingCreateRequest(BaseModel):
    event_id: uuid.UUID
    user_id: uuid.UUID
    attendee_count: int = Field(gt=0, le=10)

    @field_validator("attendee_count")
    @classmethod
    def validate_attendee_count(cls, v):
        if v <= 0:
            raise ValueError("attendee_count must be greater than 0")
        return v


class BookingResponse(BaseModel):
    status: str
    booking_id: uuid.UUID | None = None
    message: str
