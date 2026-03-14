"""
Logging Middleware - Request/response logging
"""

from fastapi import Request
from utils.logger import logger
import time
from typing import Callable


async def log_request(request: Request, call_next: Callable):
    """
    Middleware to log request and response details.
    
    Logs:
    - Request method, path, client IP
    - Response status code
    - Processing time
    """
    start_time = time.time()
    
    # Log request
    client_ip = request.client.host if request.client else "unknown"
    logger.info(
        f"→ {request.method} {request.url.path} "
        f"from {client_ip}"
    )

    # Process the request
    response = await call_next(request)

    # Calculate processing time
    process_time = time.time() - start_time

    # Log response
    logger.info(
        f"← {request.method} {request.url.path} "
        f"Status: {response.status_code} "
        f"Time: {process_time:.3f}s"
    )

    return response
