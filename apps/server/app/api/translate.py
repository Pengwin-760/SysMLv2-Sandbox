"""
Translation and parsing API endpoints
"""
from fastapi import APIRouter, HTTPException
from ..models.translation_models import TranslateRequest, TranslateResponse
from ..models.diagnostics_models import DiagnosticRequest, DiagnosticResponse
from ..services.translator_service import TranslatorService
from ..services.diagnostics_service import DiagnosticsService
from ..core.logging import logger

router = APIRouter(prefix="/translate", tags=["translate"])
translator = TranslatorService()
diagnostics_service = DiagnosticsService()

@router.post("/parse", response_model=TranslateResponse)
async def parse_sysml(request: TranslateRequest):
    """
    Parse and translate SysML v2 content

    This uses a lightweight parser for MVP functionality.
    Full semantic validation requires official SysML v2 tooling.
    """
    try:
        response = translator.translate(
            request.content,
            request.include_graph,
            request.include_mermaid
        )
        return response
    except Exception as e:
        logger.error(f"Error parsing SysML: {e}")
        raise HTTPException(status_code=500, detail=f"Parse error: {str(e)}")

@router.post("/diagnose", response_model=DiagnosticResponse)
async def diagnose_sysml(request: DiagnosticRequest):
    """
    Run diagnostics on SysML v2 content

    Provides basic syntax checking and warnings.
    Full validation requires official SysML v2 tooling.
    """
    try:
        response = diagnostics_service.diagnose(
            request.content,
            request.file_path
        )
        return response
    except Exception as e:
        logger.error(f"Error running diagnostics: {e}")
        raise HTTPException(status_code=500, detail=f"Diagnostics error: {str(e)}")
