"""
Pydantic models for snippet/template builder
"""
from pydantic import BaseModel
from typing import Optional, Literal, Dict, Any
from datetime import datetime


SnippetSource = Literal['official', 'user', 'experimental', 'work-pattern']


class SnippetBase(BaseModel):
    """Base snippet model"""
    title: str
    category: str
    description: Optional[str] = None
    body: str
    placeholders: Optional[Dict[str, str]] = None
    tags: Optional[str] = None
    source: SnippetSource = 'user'


class SnippetCreate(SnippetBase):
    """Snippet creation request"""
    pass


class SnippetUpdate(BaseModel):
    """Snippet update request (all fields optional)"""
    title: Optional[str] = None
    category: Optional[str] = None
    description: Optional[str] = None
    body: Optional[str] = None
    placeholders: Optional[Dict[str, str]] = None
    tags: Optional[str] = None
    source: Optional[SnippetSource] = None


class Snippet(SnippetBase):
    """Snippet response"""
    id: int
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True


class SnippetRenderRequest(BaseModel):
    """Request to render a snippet with placeholder values"""
    snippet_id: int
    values: Dict[str, str]


class SnippetRenderResponse(BaseModel):
    """Rendered snippet response"""
    rendered_body: str
    snippet_title: str
