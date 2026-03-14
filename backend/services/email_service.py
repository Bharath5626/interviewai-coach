"""
Email Service - Email notification handling (optional)
"""

from typing import Optional
from utils.logger import logger
from config.settings import settings


async def send_welcome_email(email: str, first_name: str) -> bool:
    """
    Send a welcome email to a newly registered user.
    This is optional - only works if SMTP is configured.
    """
    if not settings.SMTP_USERNAME or not settings.SMTP_PASSWORD:
        logger.warning("SMTP not configured, skipping welcome email")
        return False

    try:
        # In production, use aiosmtplib or similar async email library
        logger.info(f"Welcome email would be sent to {email}")
        return True
    except Exception as e:
        logger.error(f"Failed to send welcome email to {email}: {e}")
        return False


async def send_analysis_complete_email(
    email: str, first_name: str, session_id: str, overall_score: float
) -> bool:
    """
    Notify user that their interview analysis is complete.
    """
    if not settings.SMTP_USERNAME or not settings.SMTP_PASSWORD:
        logger.warning("SMTP not configured, skipping notification email")
        return False

    try:
        logger.info(
            f"Analysis complete email would be sent to {email} "
            f"for session {session_id} (score: {overall_score})"
        )
        return True
    except Exception as e:
        logger.error(f"Failed to send analysis email to {email}: {e}")
        return False


async def send_password_reset_email(email: str, reset_token: str) -> bool:
    """
    Send password reset email with a reset token link.
    """
    if not settings.SMTP_USERNAME or not settings.SMTP_PASSWORD:
        logger.warning("SMTP not configured, skipping password reset email")
        return False

    try:
        reset_link = f"{settings.FRONTEND_URL}/reset-password?token={reset_token}"
        logger.info(f"Password reset email would be sent to {email}: {reset_link}")
        return True
    except Exception as e:
        logger.error(f"Failed to send password reset email to {email}: {e}")
        return False
