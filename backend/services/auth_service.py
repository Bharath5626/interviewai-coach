"""
Authentication Service - handles user registration, login, and token management
"""

from datetime import datetime
from typing import Optional, Dict, Any
from bson import ObjectId

from config.database import get_users_collection
from utils.security import hash_password, verify_password, create_access_token
from utils.validators import validate_email, validate_password
from utils.logger import logger
from models.user import UserCreate, UserInDB, UserResponse, AuthResponse


async def create_user(user_data: UserCreate) -> Dict[str, Any]:
    """
    Register a new user.
    
    Returns dict with success status, message, and user data.
    """
    users = get_users_collection()

    # Validate email
    if not validate_email(user_data.email):
        return {"success": False, "message": "Invalid email format"}

    # Validate password
    is_valid, error_msg = validate_password(user_data.password)
    if not is_valid:
        return {"success": False, "message": error_msg}

    # Check if email already exists
    existing = await users.find_one({"email": user_data.email.lower()})
    if existing:
        return {"success": False, "message": "Email already registered"}

    # Create user document
    user_doc = {
        "email": user_data.email.lower(),
        "first_name": user_data.first_name,
        "last_name": user_data.last_name,
        "password_hash": hash_password(user_data.password[:72]),
        "profile_picture": None,
        "job_title": None,
        "target_role": None,
        "experience_level": None,
        "total_interviews": 0,
        "average_score": 0.0,
        "created_at": datetime.utcnow(),
        "updated_at": datetime.utcnow(),
        "is_active": True,
    }

    result = await users.insert_one(user_doc)
    user_id = str(result.inserted_id)

    # Generate JWT token
    token = create_access_token({"user_id": user_id, "email": user_doc["email"]})

    user_response = UserResponse(
        id=user_id,
        email=user_doc["email"],
        first_name=user_doc["first_name"],
        last_name=user_doc["last_name"],
        total_interviews=0,
        average_score=0.0,
        created_at=user_doc["created_at"],
        is_active=True,
    )

    logger.info(f"New user registered: {user_doc['email']}")

    return {
        "success": True,
        "message": "User registered successfully",
        "token": token,
        "user": user_response,
    }


async def authenticate_user(email: str, password: str) -> Dict[str, Any]:
    """
    Authenticate a user with email and password.
    
    Returns dict with success status, message, token, and user data.
    """
    users = get_users_collection()

    # Find user by email
    user_doc = await users.find_one({"email": email.lower()})
    if not user_doc:
        return {"success": False, "message": "Invalid email or password"}

    # Verify password
    if not verify_password(password, user_doc["password_hash"]):
        return {"success": False, "message": "Invalid email or password"}

    if not user_doc.get("is_active", True):
        return {"success": False, "message": "Account is deactivated"}

    user_id = str(user_doc["_id"])

    # Generate JWT token
    token = create_access_token({"user_id": user_id, "email": user_doc["email"]})

    user_response = UserResponse(
        id=user_id,
        email=user_doc["email"],
        first_name=user_doc["first_name"],
        last_name=user_doc["last_name"],
        profile_picture=user_doc.get("profile_picture"),
        job_title=user_doc.get("job_title"),
        target_role=user_doc.get("target_role"),
        experience_level=user_doc.get("experience_level"),
        total_interviews=user_doc.get("total_interviews", 0),
        average_score=user_doc.get("average_score", 0.0),
        created_at=user_doc["created_at"],
        is_active=user_doc.get("is_active", True),
    )

    logger.info(f"User logged in: {email}")

    return {
        "success": True,
        "message": "Login successful",
        "token": token,
        "user": user_response,
    }


async def get_user_by_id(user_id: str) -> Optional[Dict[str, Any]]:
    """Get user by their ID."""
    users = get_users_collection()
    user_doc = await users.find_one({"_id": ObjectId(user_id)})
    if not user_doc:
        return None

    return {
        "id": str(user_doc["_id"]),
        "email": user_doc["email"],
        "first_name": user_doc["first_name"],
        "last_name": user_doc["last_name"],
        "profile_picture": user_doc.get("profile_picture"),
        "job_title": user_doc.get("job_title"),
        "target_role": user_doc.get("target_role"),
        "experience_level": user_doc.get("experience_level"),
        "total_interviews": user_doc.get("total_interviews", 0),
        "average_score": user_doc.get("average_score", 0.0),
        "created_at": user_doc["created_at"],
        "is_active": user_doc.get("is_active", True),
    }


async def update_user(user_id: str, update_data: Dict[str, Any]) -> Dict[str, Any]:
    """Update user profile fields."""
    users = get_users_collection()

    # Remove None values
    update_fields = {k: v for k, v in update_data.items() if v is not None}
    if not update_fields:
        return {"success": False, "message": "No fields to update"}

    update_fields["updated_at"] = datetime.utcnow()

    result = await users.update_one(
        {"_id": ObjectId(user_id)},
        {"$set": update_fields},
    )

    if result.modified_count == 0:
        return {"success": False, "message": "User not found or no changes made"}

    updated_user = await get_user_by_id(user_id)
    return {"success": True, "message": "Profile updated", "user": updated_user}
