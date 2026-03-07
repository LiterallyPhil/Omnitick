from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.dependencies import get_db
from app.schemas import BookingCreateRequest, BookingResponse, ErrorResponse
from app.services import create_booking
from app.utils.exceptions import (
    ApplicationError,
    EventNotFoundError,
    CapacityExceededError,
    SeatAlreadyBookedError,
    DuplicateBookingError,
)

router = APIRouter(prefix="/api/v1/bookings", tags=["bookings"])


@router.post(
    "",
    response_model=BookingResponse,
    responses={
        404: {"model": ErrorResponse},
        400: {"model": ErrorResponse},
        409: {"model": ErrorResponse},
    },
)
async def create_booking_endpoint(
    request: BookingCreateRequest,
    db: AsyncSession = Depends(get_db),
):
    try:
        return await create_booking(db, request)
    except EventNotFoundError as e:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail={"error_code": e.error_code, "message": e.message},
        )
    except CapacityExceededError as e:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail={"error_code": e.error_code, "message": e.message},
        )
    except (SeatAlreadyBookedError, DuplicateBookingError) as e:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail={"error_code": e.error_code, "message": e.message},
        )
    except ApplicationError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail={"error_code": e.error_code, "message": e.message},
        )
