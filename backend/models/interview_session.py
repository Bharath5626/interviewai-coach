"""
Interview Session model - Database schema for interview sessions
"""

from pydantic import BaseModel, Field
from typing import Optional, List, Dict, Any
from datetime import datetime


class QuestionAnswer(BaseModel):
    """A single question-answer pair in an interview."""
    question_id: str
    question_text: str
    video_url: Optional[str] = None
    audio_url: Optional[str] = None
    transcript: Optional[str] = None
    duration: int = 0  # seconds
    answered_at: Optional[datetime] = None
    analysis_status: str = "pending"


class InterviewSessionCreate(BaseModel):
    """Fields required to start a new interview session."""
    interview_type: str  # behavioral, technical, system_design, mixed
    target_role: Optional[str] = None
    difficulty: str = "medium"
    num_questions: int = 5


class InterviewSessionInDB(BaseModel):
    """Interview session as stored in the database."""
    id: Optional[str] = Field(None, alias="_id")
    user_id: str
    interview_type: str
    target_role: Optional[str] = None
    difficulty: str = "medium"
    status: str = "created"  # created, in_progress, completed, analyzing, analyzed, failed
    questions: List[QuestionAnswer] = []
    current_question_index: int = 0
    total_questions: int = 5
    overall_score: Optional[float] = None
    started_at: Optional[datetime] = None
    completed_at: Optional[datetime] = None
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)

    class Config:
        populate_by_name = True
        json_encoders = {datetime: lambda v: v.isoformat()}


class InterviewSessionResponse(BaseModel):
    """Interview session data returned in API responses."""
    id: str
    user_id: str
    interview_type: str
    target_role: Optional[str] = None
    difficulty: str
    status: str
    questions: List[QuestionAnswer] = []
    current_question_index: int = 0
    total_questions: int = 5
    overall_score: Optional[float] = None
    started_at: Optional[datetime] = None
    completed_at: Optional[datetime] = None
    created_at: datetime

    class Config:
        json_encoders = {datetime: lambda v: v.isoformat()}


class UploadAnswerRequest(BaseModel):
    """Request body for uploading an answer."""
    question_index: int
