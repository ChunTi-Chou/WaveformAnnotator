"""Validation service for ECG data."""
from typing import Optional


class ValidationError(Exception):
    """Custom validation error."""
    pass


def validate_file_upload(filename: str, content_type: str, file_size: int, max_size: int = 10485760) -> None:
    """
    Validate uploaded file.
    
    Args:
        filename: Name of the uploaded file
        content_type: MIME type of the file
        file_size: Size of the file in bytes
        max_size: Maximum allowed file size in bytes (default 10MB)
        
    Raises:
        ValidationError: If validation fails
    """
    # Check file extension
    if not filename.endswith('.txt'):
        raise ValidationError("File must have .txt extension")
    
    # Check MIME type
    if content_type not in ['text/plain', 'application/octet-stream']:
        raise ValidationError(f"Invalid file type: {content_type}")
    
    # Check file size
    if file_size > max_size:
        raise ValidationError(
            f"File size ({file_size} bytes) exceeds maximum allowed size ({max_size} bytes)"
        )


def validate_sampling_rate(sampling_rate: int) -> None:
    """
    Validate sampling rate value.
    
    Args:
        sampling_rate: Sampling rate in Hz
        
    Raises:
        ValidationError: If sampling rate is out of range
    """
    if not 1 <= sampling_rate <= 10000:
        raise ValidationError(
            f"Sampling rate must be between 1 and 10000 Hz, got {sampling_rate}"
        )


def validate_file_content(data: list, errors: list) -> None:
    """
    Validate parsed file content.
    
    Args:
        data: List of parsed data points
        errors: List of parsing errors
        
    Raises:
        ValidationError: If content validation fails
    """
    # Check for parsing errors
    if errors:
        total_errors = len(errors)
        error_details = errors[:10]  # Show first 10 errors
        raise ValidationError(
            f"File contains {total_errors} invalid line(s). "
            f"First errors: {error_details}"
        )
    
    # Check minimum data points
    if len(data) < 10:
        raise ValidationError(
            f"File must contain at least 10 data points, found {len(data)}"
        )
    
    # Check maximum data points
    if len(data) > 1_000_000:
        raise ValidationError(
            f"File contains too many data points ({len(data)}), maximum is 1,000,000"
        )


def validate_timestamp(timestamp: float, duration: float) -> None:
    """
    Validate annotation timestamp.
    
    Args:
        timestamp: Timestamp in seconds
        duration: Signal duration in seconds
        
    Raises:
        ValidationError: If timestamp is out of range
    """
    if timestamp < 0:
        raise ValidationError("Timestamp cannot be negative")
    
    if timestamp > duration:
        raise ValidationError(
            f"Timestamp ({timestamp}s) exceeds signal duration ({duration}s)"
        )
