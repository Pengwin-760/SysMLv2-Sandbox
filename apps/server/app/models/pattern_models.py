"""
Pydantic models for pattern notebook
"""
from pydantic import BaseModel
from typing import Optional
from datetime import datetime


class PatternBase(BaseModel):
    """Base pattern model"""
    title: str
    category: str
    purpose: Optional[str] = None
    sysml_file_path: Optional[str] = None
    cameo_equivalent: Optional[str] = None
    what_worked: Optional[str] = None
    what_was_confusing: Optional[str] = None
    questions_for_team: Optional[str] = None
    reusable_snippet: Optional[str] = None
    tags: Optional[str] = None


class PatternCreate(PatternBase):
    """Pattern creation request"""
    pass


class PatternUpdate(BaseModel):
    """Pattern update request (all fields optional)"""
    title: Optional[str] = None
    category: Optional[str] = None
    purpose: Optional[str] = None
    sysml_file_path: Optional[str] = None
    cameo_equivalent: Optional[str] = None
    what_worked: Optional[str] = None
    what_was_confusing: Optional[str] = None
    questions_for_team: Optional[str] = None
    reusable_snippet: Optional[str] = None
    tags: Optional[str] = None


class Pattern(PatternBase):
    """Pattern response"""
    id: int
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True
