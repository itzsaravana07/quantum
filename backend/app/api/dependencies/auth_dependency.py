"""
Authentication and dependency injection.
"""

from typing import Optional
from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthCredentials
from app.core.security import JWTHandler, get_jwt_handler
from app.exceptions.auth_exceptions import (
    InvalidTokenException,
    TokenExpiredException,
    AuthenticationException
)
from app.core.logger import get_logger

logger = get_logger(__name__)

security = HTTPBearer()


async def get_current_user(
    credentials: HTTPAuthCredentials = Depends(security)
) -> dict:
    """Get current authenticated user from JWT token."""
    token = credentials.credentials
    
    jwt_handler = get_jwt_handler()
    payload = jwt_handler.verify_token(token)
    
    if payload is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid or expired token"
        )
    
    return payload


async def get_user_id(
    current_user: dict = Depends(get_current_user)
) -> str:
    """Get user ID from current user."""
    return current_user.get("user_id")


async def get_user_role(
    current_user: dict = Depends(get_current_user)
) -> str:
    """Get user role from current user."""
    return current_user.get("role")


def require_role(*allowed_roles: str):
    """Require user to have one of the specified roles."""
    async def role_checker(
        current_user: dict = Depends(get_current_user)
    ) -> dict:
        user_role = current_user.get("role")
        if user_role not in allowed_roles:
            logger.warning(
                "Unauthorized role access attempt",
                user_id=current_user.get("user_id"),
                required_roles=allowed_roles,
                actual_role=user_role
            )
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Insufficient permissions"
            )
        return current_user
    return role_checker


async def get_optional_user(
    credentials: Optional[HTTPAuthCredentials] = Depends(security)
) -> Optional[dict]:
    """Get current user if authenticated, None otherwise."""
    if credentials is None:
        return None
    
    token = credentials.credentials
    jwt_handler = get_jwt_handler()
    payload = jwt_handler.verify_token(token)
    
    return payload
