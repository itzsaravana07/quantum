"""
Optimization schemas.
"""

from pydantic import BaseModel, Field
from typing import Optional, List
from datetime import datetime


class ResourceAllocationRequest(BaseModel):
    """Request resource allocation optimization."""
    incident_id: str
    emergency_type: str
    severity_score: float = Field(ge=0, le=1.0)
    latitude: float
    longitude: float
    available_ambulances: int
    available_hospitals: int


class AmbulanceAllocation(BaseModel):
    """Ambulance allocation result."""
    ambulance_id: str
    estimated_arrival_time: int  # seconds
    distance: float  # kilometers
    route_optimized: bool


class HospitalAllocation(BaseModel):
    """Hospital allocation result."""
    hospital_id: str
    name: str
    distance: float  # kilometers
    current_capacity: float  # percentage
    emergency_capability: bool
    estimated_travel_time: int  # seconds


class OptimizationResult(BaseModel):
    """Complete optimization result."""
    incident_id: str
    ambulances: List[AmbulanceAllocation]
    hospitals: List[HospitalAllocation]
    estimated_total_time: int  # seconds
    optimization_score: float = Field(ge=0, le=1.0)
    quantum_score: float = Field(ge=0, le=1.0)
    created_at: datetime
    
    class Config:
        from_attributes = True


class RouteOptimization(BaseModel):
    """Route optimization request."""
    start_latitude: float
    start_longitude: float
    end_latitude: float
    end_longitude: float
    avoid_areas: Optional[List[dict]] = None
    traffic_aware: bool = True
