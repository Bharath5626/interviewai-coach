"""
User model - Database schema for users
"""

from pydantic import BaseModel, Field, EmailStr
from typing import Optional, List
from datetime import datetime
from bson import ObjectId


class PyObjectId(str):
    """Custom type for MongoDB ObjectId."""
    @classmethod
    def __get_validators__(cls):
        yield cls.validate

    @classmethod
    def validate(cls, v):
        if not ObjectId.is_valid(v):
            raise ValueError("Invalid ObjectId")
        return str(v)


class UserBase(BaseModel):
    """Base user fields."""
    email: str
    first_name: str
    last_name: str


class UserCreate(UserBase):
    """Fields required to create a new user."""
    password: str


class UserLogin(BaseModel):
    """Fields required for login."""
    email: str
    password: str


class UserUpdate(BaseModel):
    """Fields that can be updated."""
    first_name: Optional[str] = None
    last_name: Optional[str] = None
    email: Optional[str] = None
    profile_picture: Optional[str] = None
    job_title: Optional[str] = None
    target_role: Optional[str] = None
    experience_level: Optional[str] = None


class UserInDB(UserBase):
    """User as stored in the database."""
    id: Optional[str] = Field(None, alias="_id")
    password_hash: str
    profile_picture: Optional[str] = None
    job_title: Optional[str] = None
    target_role: Optional[str] = None
    experience_level: Optional[str] = None
    total_interviews: int = 0
    average_score: float = 0.0
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)
    is_active: bool = True

    class Config:
        populate_by_name = True
        json_encoders = {ObjectId: str, datetime: lambda v: v.isoformat()}


class UserResponse(UserBase):
    """User data returned in API responses (no password)."""
    id: str
    profile_picture: Optional[str] = None
    job_title: Optional[str] = None
    target_role: Optional[str] = None
    experience_level: Optional[str] = None
    total_interviews: int = 0
    average_score: float = 0.0
    created_at: datetime
    is_active: bool = True

    class Config:
        json_encoders = {datetime: lambda v: v.isoformat()}


class AuthResponse(BaseModel):
    """Response after successful authentication."""
    success: bool = True
    message: str
    token: str
    user: UserResponse
