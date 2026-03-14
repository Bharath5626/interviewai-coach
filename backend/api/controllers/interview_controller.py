"""
Interview Controller - Interview session business logic
"""

import os
import tempfile
from datetime import datetime
from typing import Dict, Any, List, Optional
from bson import ObjectId

from config.database import get_sessions_collection, get_questions_collection
from models.interview_session import (
    InterviewSessionCreate,
    InterviewSessionInDB,
    QuestionAnswer,
)
from services.video_processing.storage import upload_to_s3
from utils.logger import logger
from utils.constants import SESSION_STATUS


async def create_session(
    user_id: str, session_data: InterviewSessionCreate
) -> Dict[str, Any]:
    """
    Create a new interview session and select questions.
    """
    sessions = get_sessions_collection()
    questions_col = get_questions_collection()

    # Select questions based on type and difficulty
    query = {"is_active": True}
    if session_data.interview_type != "mixed":
        query["category"] = session_data.interview_type
    if session_data.difficulty:
        query["difficulty"] = session_data.difficulty

    questions = await questions_col.find(query).to_list(
        length=session_data.num_questions
    )

    # If not enough questions found, use defaults
    if len(questions) < session_data.num_questions:
        default_questions = _get_default_questions(
            session_data.interview_type,
            session_data.num_questions - len(questions),
        )
        questions.extend(default_questions)

    # Build question-answer entries
    qa_list = []
    for q in questions[: session_data.num_questions]:
        qa = {
            "question_id": str(q.get("_id", "")),
            "question_text": q.get("text", q.get("question_text", "")),
            "video_url": None,
            "audio_url": None,
            "transcript": None,
            "duration": 0,
            "answered_at": None,
            "analysis_status": "pending",
        }
        qa_list.append(qa)

    session_doc = {
        "user_id": user_id,
        "interview_type": session_data.interview_type,
        "target_role": session_data.target_role,
        "difficulty": session_data.difficulty,
        "status": SESSION_STATUS["CREATED"],
        "questions": qa_list,
        "current_question_index": 0,
        "total_questions": len(qa_list),
        "overall_score": None,
        "started_at": None,
        "completed_at": None,
        "created_at": datetime.utcnow(),
        "updated_at": datetime.utcnow(),
    }

    result = await sessions.insert_one(session_doc)
    session_id = str(result.inserted_id)

    logger.info(f"Interview session created: {session_id} for user {user_id}")

    return {
        "success": True,
        "message": "Interview session created",
        "session_id": session_id,
        "session": {
            "id": session_id,
            **{k: v for k, v in session_doc.items() if k != "_id"},
        },
    }


async def process_answer(
    session_id: str,
    question_index: int,
    video_file_path: str,
    user_id: str,
) -> Dict[str, Any]:
    """
    Process an uploaded video answer for a question.
    """
    sessions = get_sessions_collection()

    session = await sessions.find_one({"_id": ObjectId(session_id)})
    if not session:
        return {"success": False, "message": "Session not found"}

    if session["user_id"] != user_id:
        return {"success": False, "message": "Unauthorized"}

    if question_index >= len(session["questions"]):
        return {"success": False, "message": "Invalid question index"}

    # Upload video
    s3_key = f"videos/{user_id}/{session_id}/q{question_index}.webm"
    upload_result = await upload_to_s3(video_file_path, s3_key)

    # Update session with answer
    update_data = {
        f"questions.{question_index}.video_url": upload_result.get("url", ""),
        f"questions.{question_index}.answered_at": datetime.utcnow(),
        f"questions.{question_index}.analysis_status": "uploaded",
        "status": SESSION_STATUS["IN_PROGRESS"],
        "updated_at": datetime.utcnow(),
    }

    if session.get("started_at") is None:
        update_data["started_at"] = datetime.utcnow()

    # Move to next question
    next_index = question_index + 1
    update_data["current_question_index"] = next_index

    # Check if all questions answered
    if next_index >= session["total_questions"]:
        update_data["status"] = SESSION_STATUS["COMPLETED"]
        update_data["completed_at"] = datetime.utcnow()

    await sessions.update_one(
        {"_id": ObjectId(session_id)},
        {"$set": update_data},
    )

    logger.info(
        f"Answer uploaded for session {session_id}, question {question_index}"
    )

    return {
        "success": True,
        "message": "Answer uploaded successfully",
        "current_question_index": next_index,
        "is_complete": next_index >= session["total_questions"],
    }


async def get_session(session_id: str, user_id: str) -> Dict[str, Any]:
    """Get an interview session by ID."""
    sessions = get_sessions_collection()
    session = await sessions.find_one({"_id": ObjectId(session_id)})

    if not session:
        return {"success": False, "message": "Session not found"}

    if session["user_id"] != user_id:
        return {"success": False, "message": "Unauthorized"}

    session["id"] = str(session.pop("_id"))
    return {"success": True, "session": session}


async def get_session_results(session_id: str, user_id: str) -> Dict[str, Any]:
    """Get results for a completed session."""
    sessions = get_sessions_collection()
    session = await sessions.find_one({"_id": ObjectId(session_id)})

    if not session:
        return {"success": False, "message": "Session not found"}

    if session["user_id"] != user_id:
        return {"success": False, "message": "Unauthorized"}

    from config.database import get_results_collection
    results_col = get_results_collection()
    analysis = await results_col.find_one({"session_id": session_id})

    if analysis:
        analysis["id"] = str(analysis.pop("_id"))

    session["id"] = str(session.pop("_id"))

    return {
        "success": True,
        "session": session,
        "analysis": analysis,
    }


def _get_default_questions(interview_type: str, count: int) -> List[Dict]:
    """Generate default questions when database has insufficient questions."""
    defaults = {
        "behavioral": [
            "Tell me about a time you faced a challenge at work and how you handled it.",
            "Describe a situation where you had to work with a difficult team member.",
            "Give me an example of when you showed leadership.",
            "Tell me about a time you failed and what you learned from it.",
            "Describe a project you're most proud of and why.",
        ],
        "technical": [
            "Explain how you would design a RESTful API for a social media platform.",
            "What is the difference between SQL and NoSQL databases? When would you use each?",
            "Explain the concept of microservices architecture and its advantages.",
            "How would you optimize a slow-performing database query?",
            "Describe your experience with CI/CD pipelines.",
        ],
        "system_design": [
            "Design a URL shortening service like bit.ly.",
            "How would you design a chat application that supports millions of users?",
            "Design a video streaming service like YouTube.",
            "How would you design a notification system?",
            "Design an e-commerce recommendation engine.",
        ],
    }

    q_list = defaults.get(interview_type, defaults["behavioral"])
    result = []
    for i, text in enumerate(q_list[:count]):
        result.append({
            "_id": f"default_{interview_type}_{i}",
            "text": text,
            "category": interview_type,
            "difficulty": "medium",
        })
    return result
