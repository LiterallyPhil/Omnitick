from uuid import uuid4
from typing import Generator
from fastapi import Depends, Request

from app.core.database import get_db_session
from app.core.config import settings
from app.core.security import get_current_user


async def get_db():
    async for session in get_db_session():
        yield session


def get_settings():
    return settings


async def get_request_id(request: Request) -> str:
    request_id = request.headers.get("X-Request-ID")
    if not request_id:
        request_id = str(uuid4())
    return request_id
