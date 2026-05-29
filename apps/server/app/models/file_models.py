"""
Pydantic models for file operations
"""
from pydantic import BaseModel, Field
from typing import Optional, Literal
from datetime import datetime

class FileInfo(BaseModel):
    """Information about a file or directory"""
    name: str
    path: str
    is_directory: bool
    size: Optional[int] = None
    modified: Optional[datetime] = None
    extension: Optional[str] = None

class FileListResponse(BaseModel):
    """Response for listing files"""
    files: list[FileInfo]
    current_path: str

class FileReadRequest(BaseModel):
    """Request to read a file"""
    path: str = Field(..., description="Relative path from workspace root")

class FileReadResponse(BaseModel):
    """Response for reading a file"""
    path: str
    content: str
    size: int
    modified: datetime

class FileSaveRequest(BaseModel):
    """Request to save a file"""
    path: str = Field(..., description="Relative path from workspace root")
    content: str

class FileSaveResponse(BaseModel):
    """Response for saving a file"""
    path: str
    size: int
    message: str

class FileCreateRequest(BaseModel):
    """Request to create a file or directory"""
    path: str = Field(..., description="Relative path from workspace root")
    type: Literal["file", "directory"] = "file"
    content: Optional[str] = ""

class FileCreateResponse(BaseModel):
    """Response for creating a file"""
    path: str
    type: str
    message: str

class FileRenameRequest(BaseModel):
    """Request to rename a file or directory"""
    old_path: str
    new_path: str

class FileRenameResponse(BaseModel):
    """Response for renaming"""
    old_path: str
    new_path: str
    message: str

class FileDeleteRequest(BaseModel):
    """Request to delete a file or directory"""
    path: str

class FileDeleteResponse(BaseModel):
    """Response for deleting"""
    path: str
    message: str
