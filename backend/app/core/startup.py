"""
Application startup and shutdown events.
"""

from fastapi import FastAPI
from app.core.logger import get_logger
from app.core.supabase import get_supabase
import os

logger = get_logger(__name__)


async def startup_event(app: FastAPI) -> None:
    """Execute on application startup."""
    logger.info("Application starting up")
    
    # Create upload directories if they don't exist
    os.makedirs("./uploads/audio", exist_ok=True)
    os.makedirs("./uploads/emergency-images", exist_ok=True)
    os.makedirs("./uploads/logs", exist_ok=True)
    os.makedirs("./uploads/reports", exist_ok=True)
    
    # Initialize Supabase connection
    try:
        supabase = get_supabase()
        logger.info("Supabase client initialized")
    except Exception as e:
        logger.error("Failed to initialize Supabase", error=str(e))
    
    logger.info("Application startup complete")


async def shutdown_event(app: FastAPI) -> None:
    """Execute on application shutdown."""
    logger.info("Application shutting down")
    
    # Clean up connections
    try:
        supabase = get_supabase()
        supabase.disconnect()
        logger.info("Supabase connection closed")
    except Exception as e:
        logger.error("Error closing Supabase connection", error=str(e))
    
    logger.info("Application shutdown complete")


def setup_events(app: FastAPI) -> None:
    """Setup application lifecycle events."""
    app.add_event_handler("startup", lambda: startup_event(app))
    app.add_event_handler("shutdown", lambda: shutdown_event(app))
