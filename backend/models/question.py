"""
Question model - Database schema for interview questions
"""

from pydantic import BaseModel, Field
from typing import Optional, List
from datetime import datetime


class QuestionBase(BaseModel):
    """Base question fields."""
    text: str
    category: str  # behavioral, technical, system_design, etc.
    difficulty: str  # easy, medium, hard
    expected_duration: int = 120  # seconds
    tags: List[str] = []


class QuestionCreate(QuestionBase):
    """Fields required to create a question."""
    rubric: Optional[str] = None  # Evaluation criteria
    sample_answer: Optional[str] = None
    follow_up_questions: List[str] = []


class QuestionInDB(QuestionBase):
    """Question as stored in the database."""
    id: Optional[str] = Field(None, alias="_id")
    rubric: Optional[str] = None
    sample_answer: Optional[str] = None
    follow_up_questions: List[str] = []
    times_used: int = 0
    average_score: float = 0.0
    created_at: datetime = Field(default_factory=datetime.utcnow)
    is_active: bool = True

    class Config:
        populate_by_name = True
        json_encoders = {datetime: lambda v: v.isoformat()}


class QuestionResponse(QuestionBase):
    """Question data returned in API responses."""
    id: str
    rubric: Optional[str] = None
    follow_up_questions: List[str] = []
    times_used: int = 0
    average_score: float = 0.0

    class Config:
        json_encoders = {datetime: lambda v: v.isoformat()}


class QuestionSearch(BaseModel):
    """Search/filter parameters for questions."""
    category: Optional[str] = None
    difficulty: Optional[str] = None
    tags: Optional[List[str]] = None
    search_text: Optional[str] = None
    page: int = 1
    limit: int = 10
