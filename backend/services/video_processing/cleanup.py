"""
Cleanup module - Delete old videos and temporary files
"""

import os
import shutil
import tempfile
from datetime import datetime, timedelta
from typing import Dict, Any
from utils.logger import logger
from config.settings import settings
from config.database import get_sessions_collection


async def cleanup_old_videos(retention_days: int = None) -> Dict[str, Any]:
    """
    Delete videos older than the retention period.
    
    Args:
        retention_days: Number of days to retain videos (default from settings)
    
    Returns:
        Dict with cleanup statistics
    """
    if retention_days is None:
        retention_days = settings.VIDEO_RETENTION_DAYS

    cutoff_date = datetime.utcnow() - timedelta(days=retention_days)
    deleted_count = 0
    errors = []

    try:
        sessions = get_sessions_collection()
        
        # Find old sessions
        old_sessions = await sessions.find(
            {"created_at": {"$lt": cutoff_date}, "status": "analyzed"}
        ).to_list(length=None)

        for session in old_sessions:
            for qa in session.get("questions", []):
                video_url = qa.get("video_url", "")
                if video_url and video_url.startswith("local://"):
                    local_path = video_url.replace("local://", "")
                    if os.path.exists(local_path):
                        try:
                            os.remove(local_path)
                            deleted_count += 1
                        except Exception as e:
                            errors.append(f"Failed to delete {local_path}: {e}")

        logger.info(f"Cleanup completed: {deleted_count} files deleted")
        return {
            "success": True,
            "deleted_count": deleted_count,
            "errors": errors,
        }

    except Exception as e:
        logger.error(f"Cleanup failed: {e}")
        return {"success": False, "error": str(e)}


def cleanup_temp_files() -> int:
    """
    Clean up temporary files created during video processing.
    Returns the number of files/directories cleaned up.
    """
    cleaned = 0
    temp_dir = tempfile.gettempdir()

    try:
        for item in os.listdir(temp_dir):
            if item.startswith(("audio_", "frames_")):
                path = os.path.join(temp_dir, item)
                try:
                    if os.path.isdir(path):
                        shutil.rmtree(path)
                    else:
                        os.remove(path)
                    cleaned += 1
                except Exception:
                    pass
    except Exception as e:
        logger.error(f"Temp cleanup error: {e}")

    if cleaned > 0:
        logger.info(f"Cleaned up {cleaned} temporary files/directories")

    return cleaned
