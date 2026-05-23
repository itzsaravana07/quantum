"""
ESP32 Device schemas.
"""

from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime


class DeviceRegister(BaseModel):
    """Register ESP32 device."""
    device_id: str
    device_name: str
    device_type: str = "esp32"
    firmware_version: str
    location_name: Optional[str] = None
    latitude: Optional[float] = None
    longitude: Optional[float] = None


class DeviceHeartbeat(BaseModel):
    """Device heartbeat."""
    device_id: str
    battery_level: float = Field(ge=0, le=100)
    signal_strength: int = Field(ge=-120, le=0)  # dBm
    temperature: Optional[float] = None
    latitude: Optional[float] = None
    longitude: Optional[float] = None


class EmergencyTrigger(BaseModel):
    """Emergency trigger from device."""
    device_id: str
    trigger_type: str  # touch_sos, voice_sos, button_sos, fall_detected
    latitude: float = Field(ge=-90, le=90)
    longitude: float = Field(ge=-180, le=180)
    description: Optional[str] = None


class DeviceResponse(BaseModel):
    """Device response model."""
    id: str
    device_id: str
    device_name: str
    device_type: str
    firmware_version: str
    is_active: bool
    battery_level: Optional[float]
    signal_strength: Optional[int]
    latitude: Optional[float]
    longitude: Optional[float]
    last_heartbeat: Optional[datetime]
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True
