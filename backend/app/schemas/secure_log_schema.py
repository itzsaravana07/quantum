"""
Secure logging schemas.
"""

from pydantic import BaseModel
from typing import Optional, Dict, Any
from datetime import datetime


class SecureLogEntry(BaseModel):
    """Secure log entry."""
    id: str
    action: str
    user_id: Optional[str]
    incident_id: Optional[str]
    description: str
    ip_address: Optional[str]
    user_agent: Optional[str]
    status: str  # success, failure
    error_message: Optional[str]
    metadata: Optional[Dict[str, Any]]
    timestamp: datetime
    
    class Config:
        from_attributes = True


class AuditTrailRequest(BaseModel):
    """Audit trail query request."""
    user_id: Optional[str] = None
    incident_id: Optional[str] = None
    action: Optional[str] = None
    start_date: Optional[datetime] = None
    end_date: Optional[datetime] = None
    limit: int = 100
