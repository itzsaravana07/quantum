"""
Validation-specific exceptions.
"""

from app.exceptions.global_exception_handler import APIException
from fastapi import status


class InvalidCoordinatesException(APIException):
    """Invalid GPS coordinates."""
    def __init__(self):
        super().__init__(
            "Invalid latitude or longitude coordinates",
            status.HTTP_422_UNPROCESSABLE_ENTITY,
            "INVALID_COORDINATES"
        )


class InvalidPhoneNumberException(APIException):
    """Invalid phone number format."""
    def __init__(self):
        super().__init__(
            "Invalid phone number format",
            status.HTTP_422_UNPROCESSABLE_ENTITY,
            "INVALID_PHONE"
        )


class InvalidAudioFileException(APIException):
    """Invalid audio file."""
    def __init__(self):
        super().__init__(
            "Invalid or unsupported audio file format",
            status.HTTP_422_UNPROCESSABLE_ENTITY,
            "INVALID_AUDIO_FILE"
        )


class FileSizeExceededException(APIException):
    """File size exceeds limit."""
    def __init__(self, max_size_mb: int):
        super().__init__(
            f"File size exceeds maximum limit of {max_size_mb}MB",
            status.HTTP_413_REQUEST_ENTITY_TOO_LARGE,
            "FILE_SIZE_EXCEEDED"
        )
