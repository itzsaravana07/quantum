"""
Global exception handlers and custom exceptions.
"""

from fastapi import FastAPI, Request, status
from fastapi.responses import JSONResponse
from app.core.logger import get_logger

logger = get_logger(__name__)


class APIException(Exception):
    """Base API exception."""
    def __init__(self, message: str, status_code: int = 500, error_code: str = None):
        self.message = message
        self.status_code = status_code
        self.error_code = error_code or "INTERNAL_ERROR"
        super().__init__(self.message)


class AuthenticationException(APIException):
    """Authentication failed."""
    def __init__(self, message: str = "Authentication failed"):
        super().__init__(message, status.HTTP_401_UNAUTHORIZED, "AUTHENTICATION_FAILED")


class AuthorizationException(APIException):
    """User not authorized."""
    def __init__(self, message: str = "Not authorized"):
        super().__init__(message, status.HTTP_403_FORBIDDEN, "AUTHORIZATION_FAILED")


class NotFoundException(APIException):
    """Resource not found."""
    def __init__(self, resource: str):
        super().__init__(f"{resource} not found", status.HTTP_404_NOT_FOUND, "NOT_FOUND")


class ValidationException(APIException):
    """Validation failed."""
    def __init__(self, message: str, detail: dict = None):
        super().__init__(message, status.HTTP_422_UNPROCESSABLE_ENTITY, "VALIDATION_ERROR")
        self.detail = detail or {}


class ConflictException(APIException):
    """Resource conflict."""
    def __init__(self, message: str):
        super().__init__(message, status.HTTP_409_CONFLICT, "CONFLICT")


class IncidentException(APIException):
    """Incident-related exception."""
    def __init__(self, message: str):
        super().__init__(message, status.HTTP_400_BAD_REQUEST, "INCIDENT_ERROR")


class VoiceProcessingException(APIException):
    """Voice processing exception."""
    def __init__(self, message: str):
        super().__init__(message, status.HTTP_400_BAD_REQUEST, "VOICE_PROCESSING_ERROR")


class OptimizationException(APIException):
    """Optimization exception."""
    def __init__(self, message: str):
        super().__init__(message, status.HTTP_400_BAD_REQUEST, "OPTIMIZATION_ERROR")


def register_exception_handlers(app: FastAPI) -> None:
    """Register global exception handlers."""
    
    @app.exception_handler(APIException)
    async def api_exception_handler(request: Request, exc: APIException):
        """Handle API exceptions."""
        logger.error(
            "API Exception",
            error_code=exc.error_code,
            message=exc.message,
            path=str(request.url),
            method=request.method
        )
        
        return JSONResponse(
            status_code=exc.status_code,
            content={
                "error": exc.error_code,
                "message": exc.message,
                "status_code": exc.status_code,
            }
        )
    
    @app.exception_handler(Exception)
    async def general_exception_handler(request: Request, exc: Exception):
        """Handle general exceptions."""
        logger.error(
            "Unhandled Exception",
            error=str(exc),
            path=str(request.url),
            method=request.method,
            exc_type=type(exc).__name__
        )
        
        return JSONResponse(
            status_code=500,
            content={
                "error": "INTERNAL_SERVER_ERROR",
                "message": "An unexpected error occurred",
                "status_code": 500,
            }
        )
