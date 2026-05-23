"""
WebSocket connection manager for realtime features.
Handles WebSocket connections and message broadcasting.
"""

from typing import Set, Dict, Callable, Any
from fastapi import WebSocket
from app.core.logger import get_logger

logger = get_logger(__name__)


class WebSocketManager:
    """Manages WebSocket connections."""
    
    def __init__(self):
        """Initialize the WebSocket manager."""
        self.active_connections: Set[WebSocket] = set()
        self.user_connections: Dict[str, Set[WebSocket]] = {}
        self.incident_connections: Dict[str, Set[WebSocket]] = {}
    
    async def connect(self, websocket: WebSocket, user_id: str = None, incident_id: str = None) -> None:
        """Accept and register a WebSocket connection."""
        await websocket.accept()
        self.active_connections.add(websocket)
        
        if user_id:
            if user_id not in self.user_connections:
                self.user_connections[user_id] = set()
            self.user_connections[user_id].add(websocket)
        
        if incident_id:
            if incident_id not in self.incident_connections:
                self.incident_connections[incident_id] = set()
            self.incident_connections[incident_id].add(websocket)
        
        logger.info(
            "WebSocket connected",
            user_id=user_id,
            incident_id=incident_id,
            active_connections=len(self.active_connections)
        )
    
    def disconnect(self, websocket: WebSocket, user_id: str = None, incident_id: str = None) -> None:
        """Remove a disconnected WebSocket."""
        if websocket in self.active_connections:
            self.active_connections.remove(websocket)
        
        if user_id and user_id in self.user_connections:
            self.user_connections[user_id].discard(websocket)
            if not self.user_connections[user_id]:
                del self.user_connections[user_id]
        
        if incident_id and incident_id in self.incident_connections:
            self.incident_connections[incident_id].discard(websocket)
            if not self.incident_connections[incident_id]:
                del self.incident_connections[incident_id]
        
        logger.info(
            "WebSocket disconnected",
            user_id=user_id,
            incident_id=incident_id,
            active_connections=len(self.active_connections)
        )
    
    async def broadcast(self, message: Dict[str, Any]) -> None:
        """Broadcast message to all connected clients."""
        disconnected = set()
        for connection in self.active_connections:
            try:
                await connection.send_json(message)
            except Exception as e:
                logger.error("Failed to send broadcast message", error=str(e))
                disconnected.add(connection)
        
        for connection in disconnected:
            self.active_connections.discard(connection)
    
    async def broadcast_to_user(self, user_id: str, message: Dict[str, Any]) -> None:
        """Broadcast message to a specific user's connections."""
        if user_id not in self.user_connections:
            return
        
        disconnected = set()
        for connection in self.user_connections[user_id]:
            try:
                await connection.send_json(message)
            except Exception as e:
                logger.error("Failed to send user message", error=str(e))
                disconnected.add(connection)
        
        for connection in disconnected:
            self.user_connections[user_id].discard(connection)
    
    async def broadcast_to_incident(self, incident_id: str, message: Dict[str, Any]) -> None:
        """Broadcast message to all users watching an incident."""
        if incident_id not in self.incident_connections:
            return
        
        disconnected = set()
        for connection in self.incident_connections[incident_id]:
            try:
                await connection.send_json(message)
            except Exception as e:
                logger.error("Failed to send incident message", error=str(e))
                disconnected.add(connection)
        
        for connection in disconnected:
            self.incident_connections[incident_id].discard(connection)
    
    def get_active_connections_count(self) -> int:
        """Get number of active WebSocket connections."""
        return len(self.active_connections)
    
    def get_user_connection_count(self, user_id: str) -> int:
        """Get number of connections for a user."""
        return len(self.user_connections.get(user_id, set()))


# Global WebSocket manager instance
ws_manager = WebSocketManager()


def get_ws_manager() -> WebSocketManager:
    """Get the global WebSocket manager."""
    return ws_manager
