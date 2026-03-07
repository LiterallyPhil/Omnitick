import uuid
from app.models import Booking
from app.core.logging import get_logger

logger = get_logger(__name__)


async def send_booking_confirmation(booking_id: uuid.UUID, user_email: str, event_title: str):
    logger.info(f"email_task_queued: booking_id={booking_id}")

    from app.tasks.email_tasks import send_confirmation_email
    send_confirmation_email.delay(str(booking_id), user_email, event_title)

    logger.info(f"booking_confirmation_email_queued: booking_id={booking_id}")
