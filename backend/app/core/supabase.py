"""
Supabase client initialization and utilities.
Handles connection to PostgreSQL and realtime subscriptions.
"""

from typing import Optional, Dict, Any
from supabase import create_client, Client
from app.core.config import settings
from app.core.logger import get_logger

logger = get_logger(__name__)


class SupabaseManager:
    """Manager for Supabase connections and operations."""
    
    _instance: Optional['SupabaseManager'] = None
    _client: Optional[Client] = None
    
    def __new__(cls) -> 'SupabaseManager':
        """Implement singleton pattern."""
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance
    
    def __init__(self):
        """Initialize Supabase manager."""
        if self._client is None:
            self.connect()
    
    def connect(self) -> None:
        """Connect to Supabase."""
        try:
            self._client = create_client(
                settings.SUPABASE_URL,
                settings.SUPABASE_KEY
            )
            logger.info("Supabase connection established")
        except Exception as e:
            logger.error("Failed to connect to Supabase", error=str(e))
            raise
    
    @property
    def client(self) -> Client:
        """Get Supabase client."""
        if self._client is None:
            self.connect()
        return self._client
    
    async def execute(self, query: str) -> Dict[str, Any]:
        """Execute a raw query."""
        try:
            return await self.client.rpc(query)
        except Exception as e:
            logger.error("Query execution failed", error=str(e))
            raise
    
    def disconnect(self) -> None:
        """Disconnect from Supabase."""
        self._client = None
        logger.info("Supabase disconnected")


def get_supabase() -> SupabaseManager:
    """Get Supabase manager instance."""
    return SupabaseManager()


# Convenience function
def get_supabase_client() -> Client:
    """Get Supabase client directly."""
    return get_supabase().client
