"""
Logger configuration and utilities.
"""

import logging
import json
from datetime import datetime
from pythonjsonlogger import jsonlogger
from app.core.config import settings


def setup_logger() -> logging.Logger:
    """Configure and return the main logger."""
    logger = logging.getLogger(__name__)
    logger.setLevel(getattr(logging, settings.LOG_LEVEL))
    
    # Console handler with JSON formatter
    console_handler = logging.StreamHandler()
    json_formatter = jsonlogger.JsonFormatter(
        fmt='%(timestamp)s %(level)s %(name)s %(message)s'
    )
    console_handler.setFormatter(json_formatter)
    
    # File handler with JSON formatter
    file_handler = logging.FileHandler(settings.LOG_FILE)
    file_handler.setFormatter(json_formatter)
    
    # Add handlers to logger
    logger.addHandler(console_handler)
    logger.addHandler(file_handler)
    
    return logger


logger = setup_logger()


class StructuredLogger:
    """Structured logging wrapper."""
    
    def __init__(self, name: str):
        self.logger = logging.getLogger(name)
    
    def log(self, level: str, message: str, **kwargs):
        """Log with structured data."""
        log_data = {
            "timestamp": datetime.utcnow().isoformat(),
            "message": message,
            **kwargs
        }
        getattr(self.logger, level.lower())(json.dumps(log_data))
    
    def info(self, message: str, **kwargs):
        """Log info level."""
        self.log("INFO", message, **kwargs)
    
    def warning(self, message: str, **kwargs):
        """Log warning level."""
        self.log("WARNING", message, **kwargs)
    
    def error(self, message: str, **kwargs):
        """Log error level."""
        self.log("ERROR", message, **kwargs)
    
    def debug(self, message: str, **kwargs):
        """Log debug level."""
        self.log("DEBUG", message, **kwargs)
    
    def critical(self, message: str, **kwargs):
        """Log critical level."""
        self.log("CRITICAL", message, **kwargs)


def get_logger(name: str) -> StructuredLogger:
    """Get a structured logger instance."""
    return StructuredLogger(name)
