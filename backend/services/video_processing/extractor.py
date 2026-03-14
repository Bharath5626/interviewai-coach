"""
Video Extractor - Extract audio and frames from video files using FFmpeg
"""

import os
import tempfile
import subprocess
from typing import Dict, Any, Optional
from utils.logger import logger
from config.settings import settings


async def extract_audio(video_path: str, output_path: Optional[str] = None) -> Dict[str, Any]:
    """
    Extract audio track from a video file.
    
    Args:
        video_path: Path to the input video file
        output_path: Optional output path for audio file
    
    Returns:
        Dict with success status and audio file path
    """
    if not os.path.exists(video_path):
        return {"success": False, "error": "Video file not found"}

    if output_path is None:
        output_path = os.path.join(
            tempfile.gettempdir(),
            f"audio_{os.path.basename(video_path).rsplit('.', 1)[0]}.wav",
        )

    try:
        cmd = [
            settings.FFMPEG_PATH,
            "-i", video_path,
            "-vn",  # no video
            "-acodec", "pcm_s16le",  # WAV format
            "-ar", "16000",  # 16kHz sample rate (good for speech)
            "-ac", "1",  # mono
            "-y",  # overwrite
            output_path,
        ]

        result = subprocess.run(
            cmd, capture_output=True, text=True, timeout=120
        )

        if result.returncode != 0:
            logger.error(f"FFmpeg audio extraction failed: {result.stderr}")
            return {"success": False, "error": result.stderr}

        logger.info(f"Audio extracted: {output_path}")
        return {"success": True, "audio_path": output_path}

    except FileNotFoundError:
        logger.error("FFmpeg not found. Please install FFmpeg.")
        return {"success": False, "error": "FFmpeg not installed"}
    except subprocess.TimeoutExpired:
        return {"success": False, "error": "Audio extraction timed out"}
    except Exception as e:
        logger.error(f"Audio extraction failed: {e}")
        return {"success": False, "error": str(e)}


async def extract_frames(
    video_path: str,
    output_dir: Optional[str] = None,
    fps: float = 1.0,
) -> Dict[str, Any]:
    """
    Extract frames from a video file at a specified frame rate.
    
    Args:
        video_path: Path to the input video file
        output_dir: Optional output directory for frames
        fps: Frames per second to extract (default: 1 frame/sec)
    
    Returns:
        Dict with success status and frames directory path
    """
    if not os.path.exists(video_path):
        return {"success": False, "error": "Video file not found"}

    if output_dir is None:
        output_dir = os.path.join(
            tempfile.gettempdir(),
            f"frames_{os.path.basename(video_path).rsplit('.', 1)[0]}",
        )

    os.makedirs(output_dir, exist_ok=True)

    try:
        cmd = [
            settings.FFMPEG_PATH,
            "-i", video_path,
            "-vf", f"fps={fps}",  # extract at specified fps
            "-q:v", "2",  # quality (2 = high)
            "-y",
            os.path.join(output_dir, "frame_%04d.jpg"),
        ]

        result = subprocess.run(
            cmd, capture_output=True, text=True, timeout=120
        )

        if result.returncode != 0:
            logger.error(f"FFmpeg frame extraction failed: {result.stderr}")
            return {"success": False, "error": result.stderr}

        frame_count = len([f for f in os.listdir(output_dir) if f.endswith('.jpg')])
        logger.info(f"Extracted {frame_count} frames to {output_dir}")

        return {
            "success": True,
            "frames_dir": output_dir,
            "frame_count": frame_count,
        }

    except FileNotFoundError:
        logger.error("FFmpeg not found. Please install FFmpeg.")
        return {"success": False, "error": "FFmpeg not installed"}
    except subprocess.TimeoutExpired:
        return {"success": False, "error": "Frame extraction timed out"}
    except Exception as e:
        logger.error(f"Frame extraction failed: {e}")
        return {"success": False, "error": str(e)}


async def get_video_duration(video_path: str) -> float:
    """Get the duration of a video file in seconds."""
    try:
        cmd = [
            settings.FFMPEG_PATH.replace("ffmpeg", "ffprobe"),
            "-v", "error",
            "-show_entries", "format=duration",
            "-of", "default=noprint_wrappers=1:nokey=1",
            video_path,
        ]
        result = subprocess.run(cmd, capture_output=True, text=True, timeout=30)
        return float(result.stdout.strip()) if result.returncode == 0 else 0.0
    except Exception:
        return 0.0
