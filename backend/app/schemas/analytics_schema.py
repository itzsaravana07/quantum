"""
Analytics schemas.
"""

from pydantic import BaseModel, Field
from typing import Optional, List, Dict, Any
from datetime import datetime


class AnalyticsResponse(BaseModel):
    """Analytics response model."""
    id: str
    metric_name: str
    metric_value: float
    timestamp: datetime
    incident_id: Optional[str]
    dimensions: Optional[Dict[str, Any]]
    
    class Config:
        from_attributes = True


class ResponseTimeMetrics(BaseModel):
    """Response time metrics."""
    average_response_time: float  # seconds
    median_response_time: float
    min_response_time: float
    max_response_time: float
    p95_response_time: float
    total_incidents: int
    on_time_rate: float  # percentage


class SeverityDistribution(BaseModel):
    """Severity distribution analytics."""
    critical: int
    high: int
    medium: int
    low: int
    minimal: int
    total: int


class EmergencyHeatmap(BaseModel):
    """Emergency heatmap data."""
    latitude: float
    longitude: float
    incident_count: int
    severity_average: float
    last_incident_timestamp: Optional[datetime]


class AnalyticsPeriodRequest(BaseModel):
    """Analytics for a period."""
    start_date: datetime
    end_date: datetime
    group_by: Optional[str] = "day"  # day, week, month


class PerformanceMetrics(BaseModel):
    """System performance metrics."""
    response_time_metrics: ResponseTimeMetrics
    severity_distribution: SeverityDistribution
    incident_trends: List[Dict[str, Any]]
    optimization_improvements: float  # percentage
    quantum_acceleration: float  # percentage
