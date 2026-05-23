"""
Voice processing schemas.
"""

from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime


class VoiceReportCreate(BaseModel):
    """Create voice report."""
    audio_file_path: str
    language: str = "en"
    device_id: Optional[str] = None
    caller_phone: Optional[str] = None
    caller_name: Optional[str] = None


class VoiceTranscription(BaseModel):
    """Voice transcription result."""
    id: str
    audio_file_path: str
    transcript: str
    confidence_score: float = Field(ge=0, le=1.0)
    language: str
    processing_time_ms: float
    created_at: datetime
    
    class Config:
        from_attributes = True


class EmergencyAnalysis(BaseModel):
    """Emergency analysis from voice."""
    emergency_type: str
    severity_score: float = Field(ge=0, le=1.0)
    panic_level: int = Field(ge=1, le=5)
    urgency_score: float = Field(ge=0, le=1.0)
    keywords_detected: list
    summary: str
    confidence_score: float = Field(ge=0, le=1.0)


class VoiceAnalysisResponse(BaseModel):
    """Complete voice analysis response."""
    transcription: VoiceTranscription
    emergency_analysis: EmergencyAnalysis
    incident_suggested: bool
