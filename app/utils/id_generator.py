import uuid
from datetime import datetime


def generate_uuid() -> str:
    return str(uuid.uuid4())


def generate_booking_reference() -> str:
    now = datetime.utcnow()
    timestamp = now.strftime("%Y%m%d")
    random_suffix = uuid.uuid4().hex[:6].upper()
    return f"BKG-{timestamp}-{random_suffix}"
