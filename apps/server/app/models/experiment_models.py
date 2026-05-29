"""
Pydantic models for experiment tracker
"""
from pydantic import BaseModel
from typing import Optional, Literal
from datetime import datetime


ResultStatus = Literal['planned', 'in_progress', 'successful', 'partially_successful', 'failed', 'unclear']


class ExperimentBase(BaseModel):
    """Base experiment model"""
    title: str
    goal: Optional[str] = None
    sysml_file_paths: Optional[str] = None
    result_status: ResultStatus = 'planned'
    what_worked: Optional[str] = None
    issues_found: Optional[str] = None
    questions_for_team: Optional[str] = None
    next_steps: Optional[str] = None


class ExperimentCreate(ExperimentBase):
    """Experiment creation request"""
    pass


class ExperimentUpdate(BaseModel):
    """Experiment update request (all fields optional)"""
    title: Optional[str] = None
    goal: Optional[str] = None
    sysml_file_paths: Optional[str] = None
    result_status: Optional[ResultStatus] = None
    what_worked: Optional[str] = None
    issues_found: Optional[str] = None
    questions_for_team: Optional[str] = None
    next_steps: Optional[str] = None


class Experiment(ExperimentBase):
    """Experiment response"""
    id: int
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True
