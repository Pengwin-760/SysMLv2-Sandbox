"""
File management API endpoints
"""
from fastapi import APIRouter, HTTPException
from ..models.file_models import (
    FileListResponse,
    FileReadRequest,
    FileReadResponse,
    FileSaveRequest,
    FileSaveResponse,
    FileCreateRequest,
    FileCreateResponse,
    FileRenameRequest,
    FileRenameResponse,
    FileDeleteRequest,
    FileDeleteResponse
)
from ..services.workspace_service import WorkspaceService
from ..core.logging import logger

router = APIRouter(prefix="/files", tags=["files"])
workspace = WorkspaceService()

@router.get("/list", response_model=FileListResponse)
async def list_files(directory: str = ""):
    """List files in workspace directory"""
    try:
        files = workspace.list_files(directory)
        return FileListResponse(
            files=files,
            current_path=directory
        )
    except FileNotFoundError as e:
        raise HTTPException(status_code=404, detail=str(e))
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        logger.error(f"Error listing files: {e}")
        raise HTTPException(status_code=500, detail="Internal server error")

@router.post("/read", response_model=FileReadResponse)
async def read_file(request: FileReadRequest):
    """Read file content"""
    try:
        content, size, modified = workspace.read_file(request.path)
        return FileReadResponse(
            path=request.path,
            content=content,
            size=size,
            modified=modified
        )
    except FileNotFoundError as e:
        raise HTTPException(status_code=404, detail=str(e))
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        logger.error(f"Error reading file: {e}")
        raise HTTPException(status_code=500, detail="Internal server error")

@router.post("/save", response_model=FileSaveResponse)
async def save_file(request: FileSaveRequest):
    """Save file content"""
    try:
        path, size = workspace.save_file(request.path, request.content)
        return FileSaveResponse(
            path=path,
            size=size,
            message="File saved successfully"
        )
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        logger.error(f"Error saving file: {e}")
        raise HTTPException(status_code=500, detail="Internal server error")

@router.post("/create", response_model=FileCreateResponse)
async def create_file(request: FileCreateRequest):
    """Create new file or directory"""
    try:
        if request.type == "directory":
            path = workspace.create_directory(request.path)
            return FileCreateResponse(
                path=path,
                type="directory",
                message="Directory created successfully"
            )
        else:
            path = workspace.create_file(request.path, request.content or "")
            return FileCreateResponse(
                path=path,
                type="file",
                message="File created successfully"
            )
    except FileExistsError as e:
        raise HTTPException(status_code=409, detail=str(e))
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        logger.error(f"Error creating file: {e}")
        raise HTTPException(status_code=500, detail="Internal server error")

@router.post("/rename", response_model=FileRenameResponse)
async def rename_file(request: FileRenameRequest):
    """Rename file or directory"""
    try:
        old_path, new_path = workspace.rename(request.old_path, request.new_path)
        return FileRenameResponse(
            old_path=old_path,
            new_path=new_path,
            message="Renamed successfully"
        )
    except FileNotFoundError as e:
        raise HTTPException(status_code=404, detail=str(e))
    except FileExistsError as e:
        raise HTTPException(status_code=409, detail=str(e))
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        logger.error(f"Error renaming: {e}")
        raise HTTPException(status_code=500, detail="Internal server error")

@router.post("/delete", response_model=FileDeleteResponse)
async def delete_file(request: FileDeleteRequest):
    """Delete file or directory"""
    try:
        path = workspace.delete(request.path)
        return FileDeleteResponse(
            path=path,
            message="Deleted successfully"
        )
    except FileNotFoundError as e:
        raise HTTPException(status_code=404, detail=str(e))
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        logger.error(f"Error deleting: {e}")
        raise HTTPException(status_code=500, detail="Internal server error")
