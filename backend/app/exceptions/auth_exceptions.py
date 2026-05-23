"""
Authentication-specific exceptions.
"""

from app.exceptions.global_exception_handler import APIException
from fastapi import status


class InvalidCredentialsException(APIException):
    """Invalid login credentials."""
    def __init__(self):
        super().__init__(
            "Invalid email or password",
            status.HTTP_401_UNAUTHORIZED,
            "INVALID_CREDENTIALS"
        )


class UserNotFoundByEmailException(APIException):
    """User with email not found."""
    def __init__(self, email: str):
        super().__init__(
            f"User with email {email} not found",
            status.HTTP_404_NOT_FOUND,
            "USER_NOT_FOUND"
        )


class UserAlreadyExistsException(APIException):
    """User already exists."""
    def __init__(self, email: str):
        super().__init__(
            f"User with email {email} already exists",
            status.HTTP_409_CONFLICT,
            "USER_ALREADY_EXISTS"
        )


class TokenExpiredException(APIException):
    """JWT token expired."""
    def __init__(self):
        super().__init__(
            "Token has expired",
            status.HTTP_401_UNAUTHORIZED,
            "TOKEN_EXPIRED"
        )


class InvalidTokenException(APIException):
    """Invalid JWT token."""
    def __init__(self):
        super().__init__(
            "Invalid token",
            status.HTTP_401_UNAUTHORIZED,
            "INVALID_TOKEN"
        )
