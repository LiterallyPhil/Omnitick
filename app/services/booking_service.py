import uuid
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.exc import IntegrityError

from app.models import Event, Booking
from app.schemas import BookingCreateRequest, BookingResponse
from app.utils.exceptions import (
    EventNotFoundError,
    CapacityExceededError,
    SeatAlreadyBookedError,
    DuplicateBookingError,
    ApplicationError,
)
from app.utils.constants import BookingStatus
from app.core.logging import get_logger
from app.tasks.email_tasks import send_confirmation_email

logger = get_logger(__name__)


async def create_booking(
    db: AsyncSession,
    request: BookingCreateRequest,
) -> BookingResponse:
    logger.info(
        "booking_request_received",
        event_id=str(request.event_id),
        user_id=str(request.user_id),
        attendee_count=request.attendee_count,
    )

    event = await _validate_event(db, request.event_id)

    _check_capacity(event.remaining_capacity, request.attendee_count)

    logger.info(
        "booking_transaction_started",
        event_id=str(event.id),
        remaining_capacity=event.remaining_capacity,
    )

    try:
        await _reserve_capacity_atomic(db, event, request.attendee_count)

        booking = await _create_booking_record(db, event, request)

        await db.commit()
        await db.refresh(booking)

        logger.info(
            "booking_transaction_committed",
            booking_id=str(booking.id),
            event_id=str(event.id),
        )

    except ApplicationError:
        await db.rollback()
        raise
    except Exception as e:
        await db.rollback()
        logger.error("booking_transaction_failed", error=str(e))
        raise

    await _queue_confirmation_email(booking)

    logger.info(
        "booking_success",
        booking_id=str(booking.id),
        event_id=str(event.id),
    )

    return BookingResponse(
        status="success",
        booking_id=booking.id,
        message="Booking confirmed successfully",
    )


async def _validate_event(db: AsyncSession, event_id: uuid.UUID) -> Event:
    result = await db.execute(select(Event).where(Event.id == event_id))
    event = result.scalar_one_or_none()

    if not event:
        logger.warning("event_not_found", event_id=str(event_id))
        raise EventNotFoundError(f"Event {event_id} not found")

    if event.remaining_capacity <= 0:
        logger.warning("event_sold_out", event_id=str(event_id))
        raise EventNotFoundError("Event is sold out")

    return event


def _check_capacity(remaining_capacity: int, attendee_count: int) -> None:
    if attendee_count <= 0:
        logger.warning("invalid_attendee_count", count=attendee_count)
        raise ApplicationError("VALIDATION_ERROR", "Attendee count must be greater than 0")

    if attendee_count > remaining_capacity:
        logger.warning(
            "insufficient_capacity",
            requested=attendee_count,
            available=remaining_capacity,
        )
        raise CapacityExceededError(
            f"Requested {attendee_count} but only {remaining_capacity} spots available"
        )


async def _reserve_capacity_atomic(
    db: AsyncSession,
    event: Event,
    attendee_count: int,
) -> None:
    result = await db.execute(
        select(Event)
        .where(Event.id == event.id)
        .with_for_update()
    )
    locked_event = result.scalar_one_or_none()

    if not locked_event:
        raise EventNotFoundError("Event not found")

    if locked_event.remaining_capacity < attendee_count:
        logger.warning(
            "capacity_check_failed_after_lock",
            available=locked_event.remaining_capacity,
            requested=attendee_count,
        )
        raise CapacityExceededError("Insufficient capacity after lock")

    locked_event.remaining_capacity -= attendee_count

    logger.info(
        "booking_capacity_reserved",
        event_id=str(event.id),
        new_remaining_capacity=locked_event.remaining_capacity,
    )


async def _create_booking_record(
    db: AsyncSession,
    event: Event,
    request: BookingCreateRequest,
) -> Booking:
    booking = Booking(
        event_id=request.event_id,
        user_id=request.user_id,
        attendee_count=request.attendee_count,
        booking_status=BookingStatus.CONFIRMED.value,
    )
    db.add(booking)

    logger.info(
        "booking_record_created",
        booking_id=str(booking.id),
        event_id=str(event.id),
    )

    return booking


async def _queue_confirmation_email(booking: Booking) -> None:
    logger.info(
        "booking_email_queued",
        booking_id=str(booking.id),
    )

    send_confirmation_email.delay(str(booking.id))


async def get_booking(db: AsyncSession, booking_id: uuid.UUID) -> Booking | None:
    result = await db.execute(select(Booking).where(Booking.id == booking_id))
    return result.scalar_one_or_none()
