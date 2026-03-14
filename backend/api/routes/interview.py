"""
Interview Routes - Interview session endpoints
"""

import os
import tempfile
from fastapi import APIRouter, HTTPException, status, Depends, UploadFile, File, Form
from models.interview_session import InterviewSessionCreate
from api.controllers.interview_controller import (
    create_session,
    process_answer,
    get_session,
    get_session_results,
)
from api.middleware.auth import verify_token
from utils.logger import logger

router = APIRouter()


@router.post("/start")
async def start_interview(
    session_data: InterviewSessionCreate,
    user: dict = Depends(verify_token),
):
    """
    Start a new interview session.
    
    Request body: { interview_type, target_role, difficulty, num_questions }
    Returns: { success, session_id, session }
    """
    result = await create_session(user["user_id"], session_data)
    if not result["success"]:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=result["message"],
        )
    return result


@router.post("/upload-answer/{session_id}")
async def upload_answer(
    session_id: str,
    question_index: int = Form(...),
    video: UploadFile = File(...),
    user: dict = Depends(verify_token),
):
    """
    Upload a video answer for a question.
    
    Path: session_id
    Form: question_index (int)
    File: video (video file)
    """
    # Save uploaded file temporarily
    temp_dir = tempfile.gettempdir()
    temp_path = os.path.join(temp_dir, f"upload_{session_id}_q{question_index}.webm")

    try:
        content = await video.read()
        with open(temp_path, "wb") as f:
            f.write(content)

        result = await process_answer(
            session_id, question_index, temp_path, user["user_id"]
        )

        if not result["success"]:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=result["message"],
            )

        return result

    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Upload failed: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to upload answer",
        )
    finally:
        # Cleanup temp file
        if os.path.exists(temp_path):
            try:
                os.remove(temp_path)
            except Exception:
                pass


@router.get("/status/{session_id}")
async def get_interview_status(
    session_id: str,
    user: dict = Depends(verify_token),
):
    """
    Get the current status of an interview session.
    """
    result = await get_session(session_id, user["user_id"])
    if not result["success"]:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=result["message"],
        )
    return result


@router.get("/results/{session_id}")
async def get_results(
    session_id: str,
    user: dict = Depends(verify_token),
):
    """
    Get results for a completed interview session.
    """
    result = await get_session_results(session_id, user["user_id"])
    if not result["success"]:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=result["message"],
        )
    return result
