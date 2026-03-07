class ApplicationError(Exception):
    def __init__(self, error_code: str, message: str, http_status_code: int = 400):
        self.error_code = error_code
        self.message = message
        self.http_status_code = http_status_code
        super().__init__(message)


class EventNotFoundError(ApplicationError):
    def __init__(self, message: str = "Event not found"):
        super().__init__("EVENT_NOT_FOUND", message, 404)


class CapacityExceededError(ApplicationError):
    def __init__(self, message: str = "Insufficient event capacity"):
        super().__init__("INSUFFICIENT_CAPACITY", message, 400)


class SeatAlreadyBookedError(ApplicationError):
    def __init__(self, message: str = "Seat already booked"):
        super().__init__("SEAT_ALREADY_BOOKED", message, 409)


class DuplicateBookingError(ApplicationError):
    def __init__(self, message: str = "Duplicate booking detected"):
        super().__init__("DUPLICATE_BOOKING", message, 409)


class UserNotFoundError(ApplicationError):
    def __init__(self, message: str = "User not found"):
        super().__init__("USER_NOT_FOUND", message, 404)


class BookingNotFoundError(ApplicationError):
    def __init__(self, message: str = "Booking not found"):
        super().__init__("BOOKING_NOT_FOUND", message, 404)
