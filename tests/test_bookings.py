import pytest
from unittest.mock import AsyncMock, patch
from sqlalchemy.ext.asyncio import AsyncSession

from app.schemas import BookingCreateRequest, BookingResponse
from app.services.booking_service import create_booking, BookingError
from app.models import Event, Booking


class MockEvent:
    def __init__(self, id, remaining_capacity):
        self.id = id
        self.remaining_capacity = remaining_capacity


class MockBooking:
    def __init__(self, id):
        self.id = id


@pytest.mark.asyncio
async def test_booking_success():
    mock_db = AsyncMock(spec=AsyncSession)
    mock_result = AsyncMock()
    mock_result.scalar_one_or_none.return_value = MockEvent(id="event-1", remaining_capacity=10)
    mock_db.execute.return_value = mock_result

    mock_booking = MockBooking(id="booking-1")
    mock_db.add = Mock()
    mock_db.commit = AsyncMock()
    mock_db.refresh = AsyncMock()

    with patch("app.services.booking_service.Booking", return_value=mock_booking):
        request = BookingCreateRequest(
            event_id="event-1",
            user_id="user-1",
            attendee_count=2
        )
        result = await create_booking(mock_db, request)

        assert result.status == "success"
        assert result.booking_id == "booking-1"


@pytest.mark.asyncio
async def test_booking_fails_event_not_found():
    mock_db = AsyncMock(spec=AsyncSession)
    mock_result = AsyncMock()
    mock_result.scalar_one_or_none.return_value = None
    mock_db.execute.return_value = mock_result

    request = BookingCreateRequest(
        event_id="event-1",
        user_id="user-1",
        attendee_count=2
    )

    with pytest.raises(BookingError) as exc:
        await create_booking(mock_db, request)

    assert exc.value.error_code == "EVENT_NOT_FOUND"


@pytest.mark.asyncio
async def test_booking_fails_insufficient_capacity():
    mock_db = AsyncMock(spec=AsyncSession)
    mock_result = AsyncMock()
    mock_result.scalar_one_or_none.return_value = MockEvent(id="event-1", remaining_capacity=1)
    mock_db.execute.return_value = mock_result

    request = BookingCreateRequest(
        event_id="event-1",
        user_id="user-1",
        attendee_count=5
    )

    with pytest.raises(BookingError) as exc:
        await create_booking(mock_db, request)

    assert exc.value.error_code == "INSUFFICIENT_CAPACITY"
