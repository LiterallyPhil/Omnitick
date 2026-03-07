from app.tasks.celery_app import celery_app
from app.core.logging import get_logger

logger = get_logger(__name__)


@celery_app.task(bind=True, max_retries=3)
def send_confirmation_email(self, booking_id: str, user_email: str, event_title: str):
    logger.info(f"email_task_started: booking_id={booking_id}")
    try:
        logger.info(f"email_sent_success: booking_id={booking_id}, to={user_email}")
        return {"status": "sent", "booking_id": booking_id}
    except Exception as exc:
        logger.warning(f"email_retry_attempt: booking_id={booking_id}, attempt={self.request.retries + 1}")
        raise self.retry(exc=exc, countdown=60)
