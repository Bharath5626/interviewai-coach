"""
Storage module - Upload/download video files to/from S3
"""

import os
from typing import Dict, Any, Optional
from utils.logger import logger
from config.settings import settings


async def upload_to_s3(
    file_path: str,
    s3_key: str,
    content_type: str = "video/webm",
) -> Dict[str, Any]:
    """
    Upload a file to AWS S3.
    
    Args:
        file_path: Local file path
        s3_key: S3 object key (path in bucket)
        content_type: MIME type of the file
    
    Returns:
        Dict with success status and S3 URL
    """
    if not settings.AWS_ACCESS_KEY_ID or not settings.AWS_SECRET_ACCESS_KEY:
        logger.warning("AWS credentials not configured, storing locally")
        return {
            "success": True,
            "url": f"local://{file_path}",
            "key": s3_key,
            "storage": "local",
        }

    try:
        import boto3

        s3_client = boto3.client(
            "s3",
            aws_access_key_id=settings.AWS_ACCESS_KEY_ID,
            aws_secret_access_key=settings.AWS_SECRET_ACCESS_KEY,
            region_name=settings.AWS_REGION,
        )

        s3_client.upload_file(
            file_path,
            settings.AWS_S3_BUCKET_NAME,
            s3_key,
            ExtraArgs={"ContentType": content_type},
        )

        url = f"https://{settings.AWS_S3_BUCKET_NAME}.s3.{settings.AWS_REGION}.amazonaws.com/{s3_key}"
        logger.info(f"Uploaded to S3: {url}")

        return {"success": True, "url": url, "key": s3_key, "storage": "s3"}

    except Exception as e:
        logger.error(f"S3 upload failed: {e}")
        return {"success": False, "error": str(e)}


async def generate_signed_url(s3_key: str, expiration: int = 3600) -> Optional[str]:
    """
    Generate a pre-signed URL for downloading from S3.
    
    Args:
        s3_key: S3 object key
        expiration: URL expiration in seconds (default: 1 hour)
    
    Returns:
        Pre-signed URL string, or None on failure
    """
    if not settings.AWS_ACCESS_KEY_ID:
        return None

    try:
        import boto3

        s3_client = boto3.client(
            "s3",
            aws_access_key_id=settings.AWS_ACCESS_KEY_ID,
            aws_secret_access_key=settings.AWS_SECRET_ACCESS_KEY,
            region_name=settings.AWS_REGION,
        )

        url = s3_client.generate_presigned_url(
            "get_object",
            Params={"Bucket": settings.AWS_S3_BUCKET_NAME, "Key": s3_key},
            ExpiresIn=expiration,
        )

        return url

    except Exception as e:
        logger.error(f"Failed to generate signed URL: {e}")
        return None


async def download_from_s3(s3_key: str, local_path: str) -> Dict[str, Any]:
    """
    Download a file from S3 to local storage.
    """
    if not settings.AWS_ACCESS_KEY_ID:
        return {"success": False, "error": "AWS not configured"}

    try:
        import boto3

        s3_client = boto3.client(
            "s3",
            aws_access_key_id=settings.AWS_ACCESS_KEY_ID,
            aws_secret_access_key=settings.AWS_SECRET_ACCESS_KEY,
            region_name=settings.AWS_REGION,
        )

        os.makedirs(os.path.dirname(local_path), exist_ok=True)
        s3_client.download_file(settings.AWS_S3_BUCKET_NAME, s3_key, local_path)

        logger.info(f"Downloaded from S3: {s3_key} -> {local_path}")
        return {"success": True, "local_path": local_path}

    except Exception as e:
        logger.error(f"S3 download failed: {e}")
        return {"success": False, "error": str(e)}


async def delete_from_s3(s3_key: str) -> bool:
    """Delete a file from S3."""
    if not settings.AWS_ACCESS_KEY_ID:
        return False

    try:
        import boto3

        s3_client = boto3.client(
            "s3",
            aws_access_key_id=settings.AWS_ACCESS_KEY_ID,
            aws_secret_access_key=settings.AWS_SECRET_ACCESS_KEY,
            region_name=settings.AWS_REGION,
        )

        s3_client.delete_object(Bucket=settings.AWS_S3_BUCKET_NAME, Key=s3_key)
        logger.info(f"Deleted from S3: {s3_key}")
        return True

    except Exception as e:
        logger.error(f"S3 delete failed: {e}")
        return False
