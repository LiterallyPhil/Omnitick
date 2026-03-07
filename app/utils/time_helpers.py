from datetime import datetime, timezone


def current_utc_time() -> datetime:
    return datetime.now(timezone.utc)


def is_event_expired(event_start_time: datetime) -> bool:
    return event_start_time.replace(tzinfo=timezone.utc) < current_utc_time()
