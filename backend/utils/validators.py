"""
Validators module - Input validation functions
"""

import re
from typing import Optional


def validate_email(email: str) -> bool:
    """Validate email format."""
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return bool(re.match(pattern, email))


def validate_password(password: str) -> tuple[bool, Optional[str]]:
    """
    Validate password strength.
    Returns (is_valid, error_message).
    """
    if len(password) < 8:
        return False, "Password must be at least 8 characters long"
    if not re.search(r'[A-Z]', password):
        return False, "Password must contain at least one uppercase letter"
    if not re.search(r'[a-z]', password):
        return False, "Password must contain at least one lowercase letter"
    if not re.search(r'[0-9]', password):
        return False, "Password must contain at least one digit"
    return True, None


def validate_video_file(filename: str, file_size: int, max_size_mb: int = 500) -> tuple[bool, Optional[str]]:
    """
    Validate uploaded video file.
    Returns (is_valid, error_message).
    """
    from utils.constants import ALLOWED_VIDEO_FORMATS

    ext = filename.rsplit('.', 1)[-1].lower() if '.' in filename else ''
    if ext not in ALLOWED_VIDEO_FORMATS:
        return False, f"Invalid video format. Allowed: {', '.join(ALLOWED_VIDEO_FORMATS)}"

    max_bytes = max_size_mb * 1024 * 1024
    if file_size > max_bytes:
        return False, f"File size exceeds {max_size_mb}MB limit"

    return True, None


def validate_required(value: Optional[str], field_name: str) -> tuple[bool, Optional[str]]:
    """Validate that a required field is not empty."""
    if not value or not value.strip():
        return False, f"{field_name} is required"
    return True, None
