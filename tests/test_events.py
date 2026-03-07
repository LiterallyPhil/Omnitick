import pytest
from unittest.mock import AsyncMock
from datetime import datetime

from app.services.event_service import get_event, list_events, BookingError
from app.schemas import EventResponse


class MockEventModel:
    def __init__(self, id, title, venue, starts_at, total_capacity, remaining_capacity):
        self.id = id
        self.title = title
        self.venue = venue
        self.starts_at = starts_at
        self.total_capacity = total_capacity
        self.remaining_capacity = remaining_capacity


@pytest.mark.asyncio
async def test_get_event_success():
    mock_db = AsyncMock()
    mock_result = AsyncMock()
    mock_event = MockEventModel(
        id="event-1",
        title="Concert",
        venue="Stadium",
        starts_at=datetime(2025, 12, 31, 20, 0),
        total_capacity=1000,
        remaining_capacity=500
    )
    mock_result.scalar_one_or_none.return_value = mock_event
    mock_db.execute.return_value = mock_result

    result = await get_event(mock_db, "event-1")

    assert isinstance(result, EventResponse)
    assert result.title == "Concert"
    assert result.remaining_capacity == 500


@pytest.mark.asyncio
async def test_get_event_not_found():
    mock_db = AsyncMock()
    mock_result = AsyncMock()
    mock_result.scalar_one_or_none.return_value = None
    mock_db.execute.return_value = mock_result

    with pytest.raises(BookingError) as exc:
        await get_event(mock_db, "event-1")

    assert exc.value.error_code == "EVENT_NOT_FOUND"


@pytest.mark.asyncio
async def test_list_events():
    mock_db = AsyncMock()
    mock_result = AsyncMock()
    mock_events = [
        MockEventModel("e1", "Concert 1", "Venue 1", datetime(2025, 1, 1), 100, 50),
        MockEventModel("e2", "Concert 2", "Venue 2", datetime(2025, 2, 1), 200, 100),
    ]
    mock_result.scalars.return_value.all.return_value = mock_events
    mock_db.execute.return_value = mock_result

    result = await list_events(mock_db)

    assert len(result) == 2
    assert result[0].title == "Concert 1"
    assert result[1].remaining_capacity == 100
