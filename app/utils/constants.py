from enum import Enum


class BookingStatus(str, Enum):
    PENDING = "pending"
    CONFIRMED = "confirmed"
    CANCELLED = "cancelled"


class EventStatus(str, Enum):
    ACTIVE = "active"
    SOLD_OUT = "sold_out"
    CANCELLED = "cancelled"


MAX_BOOKING_ATTENDEES = 10
