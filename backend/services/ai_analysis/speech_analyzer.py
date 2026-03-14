"""
Speech Analyzer - Whisper integration, filler word detection, pace calculation
"""

from typing import Dict, Any, List, Optional
import os
import tempfile
from utils.logger import logger
from utils.constants import FILLER_WORDS
from config.settings import settings


async def transcribe_audio(audio_path: str) -> Dict[str, Any]:
    """
    Transcribe audio using OpenAI Whisper API.
    
    Args:
        audio_path: Path to the audio file
    
    Returns:
        Dict with transcript text and metadata
    """
    try:
        if not settings.OPENAI_API_KEY:
            logger.warning("OpenAI API key not set, returning mock transcript")
            return {
                "success": True,
                "transcript": "This is a sample transcript for testing purposes. "
                "I have experience working on complex projects and leading teams.",
                "duration": 30.0,
                "language": "en",
            }

        from openai import OpenAI

        client = OpenAI(api_key=settings.OPENAI_API_KEY)

        with open(audio_path, "rb") as audio_file:
            result = client.audio.transcriptions.create(
                model="whisper-1",
                file=audio_file,
                response_format="verbose_json",
            )

        return {
            "success": True,
            "transcript": result.text,
            "duration": getattr(result, "duration", 0.0),
            "language": getattr(result, "language", "en"),
        }
    except Exception as e:
        logger.error(f"Speech transcription failed: {e}")
        return {"success": False, "transcript": "", "error": str(e)}


def detect_filler_words(transcript: str) -> Dict[str, Any]:
    """
    Detect filler words in the transcript.
    
    Returns:
        Dict with filler word counts and details
    """
    transcript_lower = transcript.lower()
    words = transcript_lower.split()
    total_words = len(words)

    detected = []
    total_fillers = 0

    for filler in FILLER_WORDS:
        count = transcript_lower.count(filler)
        if count > 0:
            detected.append({"word": filler, "count": count})
            total_fillers += count

    filler_ratio = (total_fillers / total_words * 100) if total_words > 0 else 0

    return {
        "total_fillers": total_fillers,
        "filler_ratio": round(filler_ratio, 2),
        "detected_fillers": detected,
        "total_words": total_words,
    }


def calculate_speech_pace(transcript: str, duration_seconds: float) -> Dict[str, Any]:
    """
    Calculate speech pace (words per minute).
    
    Ideal pace: 130-160 WPM for interviews
    """
    words = transcript.split()
    word_count = len(words)
    duration_minutes = duration_seconds / 60.0 if duration_seconds > 0 else 1.0

    wpm = word_count / duration_minutes

    # Score based on ideal pace (130-160 WPM)
    if 130 <= wpm <= 160:
        pace_score = 100.0
    elif 110 <= wpm < 130 or 160 < wpm <= 180:
        pace_score = 80.0
    elif 90 <= wpm < 110 or 180 < wpm <= 200:
        pace_score = 60.0
    else:
        pace_score = 40.0

    return {
        "words_per_minute": round(wpm, 1),
        "word_count": word_count,
        "duration_minutes": round(duration_minutes, 2),
        "pace_score": pace_score,
        "pace_label": _get_pace_label(wpm),
    }


def _get_pace_label(wpm: float) -> str:
    """Get a human-readable label for speech pace."""
    if wpm < 100:
        return "Too slow"
    elif wpm < 130:
        return "Slightly slow"
    elif wpm <= 160:
        return "Ideal"
    elif wpm <= 180:
        return "Slightly fast"
    else:
        return "Too fast"


async def analyze_speech(audio_path: str) -> Dict[str, Any]:
    """
    Complete speech analysis pipeline.
    
    1. Transcribe audio
    2. Detect filler words
    3. Calculate pace
    4. Generate speech score
    """
    # Step 1: Transcribe
    transcription = await transcribe_audio(audio_path)
    if not transcription.get("success"):
        return {"success": False, "error": transcription.get("error", "Transcription failed")}

    transcript = transcription["transcript"]
    duration = transcription.get("duration", 30.0)

    # Step 2: Detect fillers
    filler_analysis = detect_filler_words(transcript)

    # Step 3: Calculate pace
    pace_analysis = calculate_speech_pace(transcript, duration)

    # Step 4: Calculate clarity score (based on fillers)
    filler_ratio = filler_analysis["filler_ratio"]
    clarity_score = max(0, 100 - (filler_ratio * 5))

    # Overall speech score
    speech_score = (
        pace_analysis["pace_score"] * 0.4
        + clarity_score * 0.4
        + 70.0 * 0.2  # placeholder confidence score
    )

    return {
        "success": True,
        "transcript": transcript,
        "duration_seconds": duration,
        "word_count": pace_analysis["word_count"],
        "words_per_minute": pace_analysis["words_per_minute"],
        "filler_word_count": filler_analysis["total_fillers"],
        "filler_words_detected": [f["word"] for f in filler_analysis["detected_fillers"]],
        "clarity_score": round(clarity_score, 1),
        "pace_score": pace_analysis["pace_score"],
        "confidence_score": 70.0,  # placeholder
        "overall_speech_score": round(speech_score, 1),
    }
