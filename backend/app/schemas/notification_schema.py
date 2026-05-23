"""
Notification schemas.
"""

from pydantic import BaseModel, EmailStr
from typing import Optional, List
from datetime import datetime
from app.core.constants import NotificationType, NotificationChannel


class NotificationCreate(BaseModel):
    """Create notification."""
    user_id: str
    notification_type: NotificationType
    title: str
    message: str
    incident_id: Optional[str] = None
    data: Optional[dict] = None


class NotificationResponse(BaseModel):
    """Notification response model."""
    id: str
    user_id: str
    notification_type: NotificationType
    title: str
    message: str
    is_read: bool
    incident_id: Optional[str]
    data: Optional[dict]
    created_at: datetime
    read_at: Optional[datetime]
    
    class Config:
        from_attributes = True


class EmailNotificationRequest(BaseModel):
    """Send email notification."""
    to_email: EmailStr
    subject: str
    body: str
    html_body: Optional[str] = None


class SMSNotificationRequest(BaseModel):
    """Send SMS notification."""
    phone_number: str
    message: str


class PushNotificationRequest(BaseModel):
    """Send push notification."""
    user_id: str
    title: str
    body: str
    data: Optional[dict] = None
