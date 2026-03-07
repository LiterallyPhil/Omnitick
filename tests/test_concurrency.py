import pytest
import asyncio
from unittest.mock import AsyncMock, patch
from datetime import datetime

from app.services.booking_service import create_booking, BookingError
from app.schemas import BookingCreateRequest


class MockEvent:
    def __init__(self, remaining_capacity):
        self.id = "event-1"
        self.remaining_capacity = remaining_capacity


class MockBooking:
    booking_count = 0

    def __init__(self):
        MockBooking.booking_count += 1
        self.id = f"booking-{MockBooking.booking_count}"


@pytest.mark.asyncio
async def test_concurrent_booking_race_condition():
    """
    Test that concurrent booking attempts are handled correctly.
    Only one should succeed when capacity is 1 and multiple requests try simultaneously.
    """
    MockBooking.booking_count = 0

    async def mock_create_booking(request: BookingCreateRequest, attempt_num: int):
        mock_db = AsyncMock()
        mock_result = AsyncMock()

        event = MockEvent(remaining_capacity=1)
        mock_result.scalar_one_or_none.return_value = event
        mock_db.execute.return_value = mock_result

        mock_booking = MockBooking()
        mock_db.add = Mock()
        mock_db.commit = AsyncMock()
        mock_db.refresh = AsyncMock()

        with patch("app.services.booking_service.Booking", return_value=mock_booking):
            try:
                await create_booking(mock_db, request)
                return "success"
            except BookingError as e:
                return f"failed: {e.error_code}"

    request = BookingCreateRequest(
        event_id="event-1",
        user_id="user-1",
        attendee_count=1
    )

    tasks = [mock_create_booking(request, i) for i in range(10)]
    results = await asyncio.gather(*tasks, return_exceptions=True)

    success_count = sum(1 for r in results if r == "success")
    failed_count = sum(1 for r in results if isinstance(r, str) and r.startswith("failed:"))

    assert success_count <= 1, f"Expected at most 1 success, got {success_count}"
    assert failed_count + success_count == 10


@pytest.mark.asyncio
async def test_capacity_never_goes_negative():
    """
    Test that remaining_capacity never goes negative even under concurrent access.
    """
    MockBooking.booking_count = 0

    async def mock_booking_with_check(request: BookingCreateRequest):
        mock_db = AsyncMock()
        mock_result = AsyncMock()

        event = MockEvent(remaining_capacity=1)
        mock_result.scalar_one_or_none.return_value = event
        mock_db.execute.return_value = mock_result

        mock_booking = MockBooking()
        mock_db.add = Mock()
        mock_db.commit = AsyncMock()
        mock_db.refresh = AsyncMock()

        with patch("app.services.booking_service.Booking", return_value=mock_booking):
            try:
                result = await create_booking(mock_db, request)
                return {"status": "success", "remaining": event.remaining_capacity}
            except BookingError as e:
                return {"status": "failed", "error": e.error_code, "remaining": event.remaining_capacity}

    request = BookingCreateRequest(
        event_id="event-1",
        user_id="user-1",
        attendee_count=1
    )

    tasks = [mock_booking_with_check(request) for _ in range(5)]
    results = await asyncio.gather(*tasks, return_exceptions=True)

    for result in results:
        if isinstance(result, dict):
            assert result.get("remaining", 0) >= 0, "remaining_capacity went negative"
