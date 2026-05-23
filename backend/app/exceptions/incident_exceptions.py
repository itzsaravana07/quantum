"""
Incident-specific exceptions.
"""

from app.exceptions.global_exception_handler import APIException
from fastapi import status


class IncidentNotFoundExceptiondef(APIException):
    """Incident not found."""
    def __init__(self, incident_id: str):
        super().__init__(
            f"Incident {incident_id} not found",
            status.HTTP_404_NOT_FOUND,
            "INCIDENT_NOT_FOUND"
        )


class InvalidIncidentStatusException(APIException):
    """Invalid incident status transition."""
    def __init__(self, current_status: str, new_status: str):
        super().__init__(
            f"Cannot transition from {current_status} to {new_status}",
            status.HTTP_400_BAD_REQUEST,
            "INVALID_STATUS_TRANSITION"
        )


class IncidentAlreadyAssignedException(APIException):
    """Incident already assigned."""
    def __init__(self):
        super().__init__(
            "Incident already has an assigned responder",
            status.HTTP_409_CONFLICT,
            "ALREADY_ASSIGNED"
        )
