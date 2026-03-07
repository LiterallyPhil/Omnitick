from pydantic import BaseModel


class HealthResponse(BaseModel):
    status: str
    database_status: str
    redis_status: str
