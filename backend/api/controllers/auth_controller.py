"""
Auth Controller - Authentication business logic
"""

from typing import Dict, Any
from models.user import UserCreate, UserLogin, UserUpdate
from services.auth_service import (
    create_user,
    authenticate_user,
    get_user_by_id,
    update_user,
)
from services.email_service import send_welcome_email
from utils.logger import logger


async def handle_signup(user_data: UserCreate) -> Dict[str, Any]:
    """Handle user registration."""
    result = await create_user(user_data)

    if result["success"]:
        # Send welcome email (non-blocking)
        try:
            await send_welcome_email(user_data.email, user_data.first_name)
        except Exception:
            pass  # Don't fail signup if email fails

    return result


async def handle_login(login_data: UserLogin) -> Dict[str, Any]:
    """Handle user login."""
    return await authenticate_user(login_data.email, login_data.password)


async def handle_get_profile(user_id: str) -> Dict[str, Any]:
    """Get the current user's profile."""
    user = await get_user_by_id(user_id)
    if not user:
        return {"success": False, "message": "User not found"}
    return {"success": True, "user": user}


async def handle_update_profile(
    user_id: str, update_data: UserUpdate
) -> Dict[str, Any]:
    """Update user profile."""
    return await update_user(user_id, update_data.model_dump(exclude_none=True))
