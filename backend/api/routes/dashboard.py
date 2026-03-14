"""
Dashboard Routes - Dashboard data endpoints
"""

from fastapi import APIRouter, HTTPException, status, Depends, Query
from api.controllers.dashboard_controller import (
    calculate_stats,
    get_user_history,
    get_progress,
)
from api.middleware.auth import verify_token

router = APIRouter()


@router.get("/stats")
async def get_dashboard_stats(user: dict = Depends(verify_token)):
    """
    Get dashboard statistics for the current user.
    
    Returns: interview count, averages, trends, etc.
    """
    result = await calculate_stats(user["user_id"])
    if not result["success"]:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to fetch stats",
        )
    return result


@router.get("/history")
async def get_history(
    page: int = Query(1, ge=1),
    limit: int = Query(10, ge=1, le=50),
    user: dict = Depends(verify_token),
):
    """
    Get paginated interview history.
    
    Query params: page (default 1), limit (default 10, max 50)
    """
    result = await get_user_history(user["user_id"], page, limit)
    return result


@router.get("/progress")
async def get_user_progress(user: dict = Depends(verify_token)):
    """
    Get user progress over time with score trends.
    """
    result = await get_progress(user["user_id"])
    return result
