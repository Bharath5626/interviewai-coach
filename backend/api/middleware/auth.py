"""
Auth Middleware - JWT verification and current user extraction
"""

from fastapi import Request, HTTPException, status, Depends
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from typing import Optional, Dict, Any
from utils.security import decode_access_token
from utils.logger import logger

security = HTTPBearer()


async def verify_token(
    credentials: HTTPAuthorizationCredentials = Depends(security),
) -> Dict[str, Any]:
    """
    Verify JWT token from Authorization header.
    Use as a dependency in protected routes.
    
    Usage:
        @router.get("/protected")
        async def protected_route(user: dict = Depends(verify_token)):
            return {"user_id": user["user_id"]}
    """
    token = credentials.credentials

    payload = decode_access_token(token)
    if payload is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid or expired token",
            headers={"WWW-Authenticate": "Bearer"},
        )

    return payload


async def get_current_user(
    credentials: HTTPAuthorizationCredentials = Depends(security),
) -> Dict[str, Any]:
    """
    Get the current authenticated user's data from token.
    Returns the decoded JWT payload containing user_id and email.
    """
    return await verify_token(credentials)


async def get_optional_user(request: Request) -> Optional[Dict[str, Any]]:
    """
    Optionally get the current user if a valid token is present.
    Returns None if no token or invalid token.
    """
    auth_header = request.headers.get("Authorization")
    if not auth_header or not auth_header.startswith("Bearer "):
        return None

    token = auth_header.split(" ")[1]
    return decode_access_token(token)
