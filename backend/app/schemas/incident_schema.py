"""
Incident schemas.
"""

from pydantic import BaseModel, Field
from typing import Optional, List
from datetime import datetime
from app.core.constants import EmergencyType, IncidentStatus, SeverityLevel


class IncidentCreate(BaseModel):
    """Create incident request."""
    title: str = Field(..., min_length=5, max_length=200)
    description: str = Field(..., min_length=10)
    emergency_type: EmergencyType
    latitude: float = Field(..., ge=-90, le=90)
    longitude: float = Field(..., ge=-180, le=180)
    phone: Optional[str] = None
    caller_name: Optional[str] = None
    severity_score: float = Field(default=0.5, ge=0, le=1.0)
    panic_score: float = Field(default=0.5, ge=0, le=1.0)
    voice_transcript: Optional[str] = None


class IncidentUpdate(BaseModel):
    """Update incident request."""
    status: Optional[IncidentStatus] = None
    severity_score: Optional[float] = Field(None, ge=0, le=1.0)
    panic_score: Optional[float] = Field(None, ge=0, le=1.0)
    description: Optional[str] = None


class IncidentResponse(BaseModel):
    """Incident response model."""
    id: str
    title: str
    description: str
    emergency_type: EmergencyType
    status: IncidentStatus
    latitude: float
    longitude: float
    severity_score: float
    panic_score: float
    ai_confidence_score: float
    voice_transcript: Optional[str]
    caller_name: Optional[str]
    phone: Optional[str]
    created_by: str
    created_at: datetime
    updated_at: datetime
    resolved_at: Optional[datetime]
    
    class Config:
        from_attributes = True


class IncidentListResponse(BaseModel):
    """Paginated incident list response."""
    total: int
    page: int
    page_size: int
    items: List[IncidentResponse]


class IncidentAssignment(BaseModel):
    """Assign responder to incident."""
    responder_id: str
    incident_id: str


class IncidentStatusUpdate(BaseModel):
    """Update incident status."""
    status: IncidentStatus
    notes: Optional[str] = None
