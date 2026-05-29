"""
Pydantic models for events and metrics
"""
from pydantic import BaseModel
from typing import Optional, Dict, Any
from datetime import datetime


class Event(BaseModel):
    """Event logged by the application"""
    event_type: str
    file_path: Optional[str] = None
    payload: Optional[Dict[str, Any]] = None


class EventCreate(Event):
    """Event creation request"""
    pass


class EventResponse(Event):
    """Event response with ID and timestamp"""
    id: int
    timestamp: datetime


class SessionMetrics(BaseModel):
    """Metrics for current session"""
    session_duration_seconds: int
    files_opened: int
    files_saved: int
    files_created: int
    translate_attempts: int
    diagnostics_count: int
    clean_parse_ratio: float


class DiagnosticsAnalytics(BaseModel):
    """Analytics for diagnostics"""
    total_diagnostics: int
    errors: int
    warnings: int
    info: int
    by_file: Dict[str, int]
    by_type: Dict[str, int]
    most_common_issues: list[Dict[str, Any]]
