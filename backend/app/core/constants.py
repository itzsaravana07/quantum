"""
Application constants and enumerations.
"""

from enum import Enum
from typing import Dict, List


class EmergencyType(str, Enum):
    """Types of emergencies."""
    MEDICAL = "medical"
    FIRE = "fire"
    ACCIDENT = "accident"
    CRIME = "crime"
    NATURAL_DISASTER = "natural_disaster"
    HAZMAT = "hazmat"
    DROWNING = "drowning"
    OTHER = "other"


class IncidentStatus(str, Enum):
    """Incident lifecycle status."""
    REPORTED = "reported"
    DISPATCHED = "dispatched"
    IN_PROGRESS = "in_progress"
    PAUSED = "paused"
    RESOLVED = "resolved"
    CANCELLED = "cancelled"
    ARCHIVED = "archived"


class ResponderStatus(str, Enum):
    """Responder availability status."""
    AVAILABLE = "available"
    EN_ROUTE = "en_route"
    ON_SCENE = "on_scene"
    BUSY = "busy"
    OFF_DUTY = "off_duty"
    BREAK = "break"


class UserRole(str, Enum):
    """User roles in the system."""
    ADMIN = "admin"
    DISPATCHER = "dispatcher"
    RESPONDER = "responder"
    HOSPITAL_STAFF = "hospital_staff"
    IOT_DEVICE = "iot_device"


class SeverityLevel(int, Enum):
    """Severity levels from 1 to 5."""
    CRITICAL = 5
    HIGH = 4
    MEDIUM = 3
    LOW = 2
    MINIMAL = 1


class PanicLevel(int, Enum):
    """Caller panic level assessment."""
    CONTROLLED = 1
    SLIGHTLY_ANXIOUS = 2
    MODERATELY_ANXIOUS = 3
    HIGHLY_ANXIOUS = 4
    PANICKED = 5


class NotificationType(str, Enum):
    """Types of notifications."""
    INCIDENT_CREATED = "incident_created"
    INCIDENT_UPDATED = "incident_updated"
    RESPONDER_ASSIGNED = "responder_assigned"
    RESPONDER_ARRIVED = "responder_arrived"
    INCIDENT_RESOLVED = "incident_resolved"
    EMERGENCY_ALERT = "emergency_alert"
    SYSTEM_ALERT = "system_alert"


class NotificationChannel(str, Enum):
    """Notification delivery channels."""
    EMAIL = "email"
    SMS = "sms"
    PUSH = "push"
    WEBSOCKET = "websocket"
    IN_APP = "in_app"


class AmbulanceStatus(str, Enum):
    """Ambulance operational status."""
    AVAILABLE = "available"
    RESPONDING = "responding"
    ON_SCENE = "on_scene"
    TRANSPORTING = "transporting"
    AT_HOSPITAL = "at_hospital"
    RETURNING = "returning"
    MAINTENANCE = "maintenance"


class HospitalFacilityType(str, Enum):
    """Hospital facility types."""
    TRAUMA_CENTER = "trauma_center"
    URGENT_CARE = "urgent_care"
    ER_ONLY = "er_only"
    GENERAL_HOSPITAL = "general_hospital"
    SPECIALIZED_CLINIC = "specialized_clinic"


# Emergency severity mapping
SEVERITY_KEYWORDS: Dict[str, float] = {
    # Medical
    "unconscious": 0.95,
    "unresponsive": 0.95,
    "cardiac": 0.95,
    "chest pain": 0.90,
    "difficulty breathing": 0.90,
    "severe bleeding": 0.90,
    "poisoning": 0.85,
    "overdose": 0.85,
    "stroke": 0.90,
    "heart attack": 0.95,
    "severe burn": 0.90,
    
    # Fire
    "fire": 0.85,
    "explosion": 0.95,
    "smoke": 0.70,
    "trapped": 0.90,
    
    # Accident
    "accident": 0.60,
    "collision": 0.70,
    "crash": 0.75,
    "vehicle": 0.65,
    "injury": 0.70,
    
    # Crime
    "robbery": 0.70,
    "assault": 0.80,
    "stabbing": 0.90,
    "shooting": 0.95,
    "kidnapping": 0.95,
    
    # Natural Disaster
    "earthquake": 0.85,
    "flood": 0.75,
    "tornado": 0.85,
    "hurricane": 0.80,
    "tsunami": 0.90,
}

# Panic detection keywords
PANIC_KEYWORDS: List[str] = [
    "help",
    "emergency",
    "dying",
    "dead",
    "please",
    "hurry",
    "quickly",
    "urgent",
    "danger",
    "terrified",
    "afraid",
    "scared",
    "screaming",
    "panicked",
    "distressed",
]

# Response time standards (in minutes)
RESPONSE_TIME_STANDARDS: Dict[str, int] = {
    "CRITICAL": 4,
    "HIGH": 8,
    "MEDIUM": 15,
    "LOW": 30,
    "MINIMAL": 60,
}

# Default pagination
DEFAULT_PAGE_SIZE = 20
MAX_PAGE_SIZE = 100

# Cache durations (seconds)
CACHE_DURATION_SHORT = 300  # 5 minutes
CACHE_DURATION_MEDIUM = 1800  # 30 minutes
CACHE_DURATION_LONG = 3600  # 1 hour

# WebSocket
WEBSOCKET_HEARTBEAT_INTERVAL = 30
WEBSOCKET_PING_INTERVAL = 25

# Quantum parameters
QUANTUM_CIRCUIT_DEPTH = 4
QUANTUM_SHOTS = 1000
QUANTUM_OPTIMIZATION_THRESHOLD = 0.75
