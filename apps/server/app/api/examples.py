"""
Examples and library browser API endpoints
"""
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from ..models.file_models import FileInfo
from ..services.release_repo_service import ReleaseRepoService
from ..core.logging import logger

router = APIRouter(prefix="/examples", tags=["examples"])
repo_service = ReleaseRepoService()

class ExampleReadRequest(BaseModel):
    """Request to read an example"""
    path: str
    type: str = "sysml"  # "sysml" or "kerml"

class ExampleReadResponse(BaseModel):
    """Response for reading an example"""
    path: str
    content: str
    type: str

class CopyToWorkspaceRequest(BaseModel):
    """Request to copy example to workspace"""
    source_path: str
    dest_path: str
    source_type: str = "example"  # "example" or "library"

class CopyToWorkspaceResponse(BaseModel):
    """Response for copying to workspace"""
    dest_path: str
    message: str

@router.get("/available")
async def check_availability():
    """Check if SysML-v2-Release repository is available"""
    available = repo_service.is_available()
    return {
        "available": available,
        "message": "Repository available" if available else "Repository not found"
    }

@router.get("/list")
async def list_examples(example_type: str = "sysml") -> list[FileInfo]:
    """List available examples"""
    try:
        files = repo_service.list_examples(example_type)
        return files
    except FileNotFoundError as e:
        raise HTTPException(status_code=404, detail=str(e))
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        logger.error(f"Error listing examples: {e}")
        raise HTTPException(status_code=500, detail="Internal server error")

@router.get("/library/list")
async def list_library_files() -> list[FileInfo]:
    """List library files"""
    try:
        files = repo_service.list_library_files()
        return files
    except FileNotFoundError as e:
        raise HTTPException(status_code=404, detail=str(e))
    except Exception as e:
        logger.error(f"Error listing library files: {e}")
        raise HTTPException(status_code=500, detail="Internal server error")

@router.post("/read", response_model=ExampleReadResponse)
async def read_example(request: ExampleReadRequest):
    """Read an example file"""
    try:
        content = repo_service.read_example(request.path, request.type)
        return ExampleReadResponse(
            path=request.path,
            content=content,
            type=request.type
        )
    except FileNotFoundError as e:
        raise HTTPException(status_code=404, detail=str(e))
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        logger.error(f"Error reading example: {e}")
        raise HTTPException(status_code=500, detail="Internal server error")

@router.post("/copy", response_model=CopyToWorkspaceResponse)
async def copy_to_workspace(request: CopyToWorkspaceRequest):
    """Copy example or library file to workspace"""
    try:
        dest_path = repo_service.copy_to_workspace(
            request.source_path,
            request.dest_path,
            request.source_type
        )
        return CopyToWorkspaceResponse(
            dest_path=dest_path,
            message="Copied successfully"
        )
    except FileNotFoundError as e:
        raise HTTPException(status_code=404, detail=str(e))
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        logger.error(f"Error copying to workspace: {e}")
        raise HTTPException(status_code=500, detail="Internal server error")
