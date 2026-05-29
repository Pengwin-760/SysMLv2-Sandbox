"""
Pydantic models for diagnostics
"""
from pydantic import BaseModel
from typing import Optional, Literal

class DiagnosticRequest(BaseModel):
    """Request for diagnostics"""
    content: str
    file_path: Optional[str] = None

class DiagnosticMessage(BaseModel):
    """Single diagnostic message"""
    severity: Literal["error", "warning", "info", "hint"]
    message: str
    line: Optional[int] = None
    column: Optional[int] = None
    end_line: Optional[int] = None
    end_column: Optional[int] = None
    code: Optional[str] = None
    source: str = "sysml_sandbox"

class DiagnosticResponse(BaseModel):
    """Response with diagnostics"""
    diagnostics: list[DiagnosticMessage]
    error_count: int
    warning_count: int
    info_count: int
