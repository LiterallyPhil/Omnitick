from app.tasks.celery_app import celery_app
from app.tasks.email_tasks import send_confirmation_email

__all__ = ["celery_app", "send_confirmation_email"]
