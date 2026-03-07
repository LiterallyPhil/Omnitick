from pydantic import BaseModel
from typing import Any


class ErrorResponse(BaseModel):
    status: str = "error"
    error_code: str
    message: str
    details: dict[str, Any] | None = None


EVENT_NOT_FOUND = "EVENT_NOT_FOUND"
INSUFFICIENT_CAPACITY = "INSUFFICIENT_CAPACITY"
DUPLICATE_BOOKING = "DUPLICATE_BOOKING"
VALIDATION_ERROR = "VALIDATION_ERROR"
USER_NOT_FOUND = "USER_NOT_FOUND"
BOOKING_NOT_FOUND = "BOOKING_NOT_FOUND"
