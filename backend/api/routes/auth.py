"""
Auth Routes - Authentication endpoints (login, signup, logout, profile)
"""

from fastapi import APIRouter, HTTPException, status, Depends
from models.user import UserCreate, UserLogin, UserUpdate
from api.controllers.auth_controller import (
    handle_signup,
    handle_login,
    handle_get_profile,
    handle_update_profile,
)
from api.middleware.auth import verify_token

router = APIRouter()


@router.post("/signup")
async def signup(user_data: UserCreate):
    """
    Register a new user account.
    
    Request body: { email, first_name, last_name, password }
    Returns: { success, message, token, user }
    """
    result = await handle_signup(user_data)
    if not result["success"]:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=result["message"],
        )
    return result


@router.post("/login")
async def login(login_data: UserLogin):
    """
    Login with email and password.
    
    Request body: { email, password }
    Returns: { success, message, token, user }
    """
    result = await handle_login(login_data)
    if not result["success"]:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail=result["message"],
        )
    return result


@router.post("/logout")
async def logout(user: dict = Depends(verify_token)):
    """
    Logout the current user.
    Note: JWT tokens are stateless, so logout is client-side.
    """
    return {"success": True, "message": "Logged out successfully"}


@router.get("/me")
async def get_current_user(user: dict = Depends(verify_token)):
    """
    Get the current authenticated user's profile.
    Requires: Bearer token in Authorization header
    """
    result = await handle_get_profile(user["user_id"])
    if not result["success"]:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=result["message"],
        )
    return result


@router.put("/profile")
async def update_profile(
    update_data: UserUpdate,
    user: dict = Depends(verify_token),
):
    """
    Update the current user's profile.
    Requires: Bearer token
    """
    result = await handle_update_profile(user["user_id"], update_data)
    if not result["success"]:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=result["message"],
        )
    return result
