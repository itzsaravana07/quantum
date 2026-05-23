"""
Responder schemas.
"""

from pydantic import BaseModel, Field, EmailStr
from typing import Optional
from datetime import datetime
from app.core.constants import ResponderStatus


class ResponderCreate(BaseModel):
    """Create responder."""
    email: EmailStr
    full_name: str
    phone: str
    emergency_service: str  # ambulance, fire, police, hospital
    station_id: Optional[str] = None
    vehicle_id: Optional[str] = None


class ResponderUpdate(BaseModel):
    """Update responder."""
    status: Optional[ResponderStatus] = None
    latitude: Optional[float] = None
    longitude: Optional[float] = None
    current_incident_id: Optional[str] = None
    is_available: Optional[bool] = None


class ResponderResponse(BaseModel):
    """Responder response model."""
    id: str
    email: str
    full_name: str
    phone: str
    emergency_service: str
    status: ResponderStatus
    is_available: bool
    latitude: Optional[float]
    longitude: Optional[float]
    current_incident_id: Optional[str]
    station_id: Optional[str]
    vehicle_id: Optional[str]
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True


class ResponderLocationUpdate(BaseModel):
    """Update responder location."""
    latitude: float = Field(ge=-90, le=90)
    longitude: float = Field(ge=-180, le=180)


class ResponderStatusUpdate(BaseModel):
    """Update responder status."""
    status: ResponderStatus
    incident_id: Optional[str] = None
