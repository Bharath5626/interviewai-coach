"""
Rate Limiting Middleware - Prevent API abuse
"""

from fastapi import Request, HTTPException, status
from collections import defaultdict
import time
from typing import Dict, Tuple
from utils.constants import RATE_LIMIT_REQUESTS, RATE_LIMIT_WINDOW
from utils.logger import logger

# In-memory rate limit store (use Redis in production)
_rate_limit_store: Dict[str, list] = defaultdict(list)


def check_rate_limit(client_ip: str, limit: int = None, window: int = None) -> Tuple[bool, int]:
    """
    Check if a client has exceeded the rate limit.
    
    Args:
        client_ip: Client's IP address
        limit: Maximum requests allowed (default: from constants)
        window: Time window in seconds (default: from constants)
    
    Returns:
        Tuple of (is_allowed, remaining_requests)
    """
    if limit is None:
        limit = RATE_LIMIT_REQUESTS
    if window is None:
        window = RATE_LIMIT_WINDOW

    now = time.time()
    cutoff = now - window

    # Remove old entries
    _rate_limit_store[client_ip] = [
        t for t in _rate_limit_store[client_ip] if t > cutoff
    ]

    current_count = len(_rate_limit_store[client_ip])

    if current_count >= limit:
        return False, 0

    # Record this request
    _rate_limit_store[client_ip].append(now)
    remaining = limit - current_count - 1

    return True, remaining


async def rate_limit_middleware(request: Request, call_next):
    """
    Middleware to enforce rate limiting on all requests.
    """
    client_ip = request.client.host if request.client else "unknown"
    
    is_allowed, remaining = check_rate_limit(client_ip)

    if not is_allowed:
        logger.warning(f"Rate limit exceeded for {client_ip}")
        raise HTTPException(
            status_code=status.HTTP_429_TOO_MANY_REQUESTS,
            detail="Too many requests. Please try again later.",
        )

    response = await call_next(request)
    response.headers["X-RateLimit-Remaining"] = str(remaining)

    return response
