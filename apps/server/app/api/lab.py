"""
API endpoints for Evaluation Lab features
"""
from fastapi import APIRouter, HTTPException, Query
from typing import Optional, List
from datetime import datetime, timedelta
from ..models.event_models import EventCreate, SessionMetrics, DiagnosticsAnalytics
from ..models.pattern_models import Pattern, PatternCreate, PatternUpdate
from ..models.experiment_models import Experiment, ExperimentCreate, ExperimentUpdate
from ..models.snippet_models import (
    Snippet, SnippetCreate, SnippetUpdate, SnippetRenderRequest, SnippetRenderResponse
)
from ..services.event_service import EventService
from ..services.pattern_service import PatternService
from ..services.experiment_service import ExperimentService
from ..services.snippet_service import SnippetService
from ..services.workspace_analysis_service import WorkspaceAnalysisService

router = APIRouter(prefix="/api/lab", tags=["Evaluation Lab"])

# Events and Metrics Endpoints

@router.post("/events")
async def log_event(event: EventCreate):
    """Log an event"""
    event_id = EventService.log_event(event)
    if event_id:
        return {"id": event_id, "message": "Event logged"}
    raise HTTPException(status_code=500, detail="Failed to log event")


@router.get("/metrics/session", response_model=SessionMetrics)
async def get_session_metrics(hours_ago: int = Query(8, ge=1, le=24)):
    """Get metrics for current session"""
    session_start = datetime.now() - timedelta(hours=hours_ago)
    return EventService.get_session_metrics(session_start)


@router.get("/metrics/diagnostics", response_model=DiagnosticsAnalytics)
async def get_diagnostics_analytics():
    """Get diagnostics analytics"""
    return EventService.get_diagnostics_analytics()


@router.get("/metrics/workspace")
async def get_workspace_metrics():
    """Get workspace summary metrics"""
    summary = WorkspaceAnalysisService.get_workspace_summary()
    complexity = WorkspaceAnalysisService.get_complexity_metrics()
    return {
        "summary": summary,
        "complexity": complexity
    }


# Pattern Notebook Endpoints

@router.post("/patterns", response_model=Pattern)
async def create_pattern(pattern: PatternCreate):
    """Create a new pattern"""
    pattern_id = PatternService.create_pattern(pattern)
    if pattern_id:
        created = PatternService.get_pattern(pattern_id)
        if created:
            return created
    raise HTTPException(status_code=500, detail="Failed to create pattern")


@router.get("/patterns", response_model=List[Pattern])
async def get_patterns(category: Optional[str] = None):
    """Get all patterns, optionally filtered by category"""
    return PatternService.get_patterns(category)


@router.get("/patterns/{pattern_id}", response_model=Pattern)
async def get_pattern(pattern_id: int):
    """Get a pattern by ID"""
    pattern = PatternService.get_pattern(pattern_id)
    if pattern:
        return pattern
    raise HTTPException(status_code=404, detail="Pattern not found")


@router.put("/patterns/{pattern_id}", response_model=Pattern)
async def update_pattern(pattern_id: int, update: PatternUpdate):
    """Update a pattern"""
    success = PatternService.update_pattern(pattern_id, update)
    if success:
        updated = PatternService.get_pattern(pattern_id)
        if updated:
            return updated
    raise HTTPException(status_code=500, detail="Failed to update pattern")


@router.delete("/patterns/{pattern_id}")
async def delete_pattern(pattern_id: int):
    """Delete a pattern"""
    success = PatternService.delete_pattern(pattern_id)
    if success:
        return {"message": "Pattern deleted"}
    raise HTTPException(status_code=500, detail="Failed to delete pattern")


# Experiment Tracker Endpoints

@router.post("/experiments", response_model=Experiment)
async def create_experiment(experiment: ExperimentCreate):
    """Create a new experiment"""
    experiment_id = ExperimentService.create_experiment(experiment)
    if experiment_id:
        created = ExperimentService.get_experiment(experiment_id)
        if created:
            return created
    raise HTTPException(status_code=500, detail="Failed to create experiment")


@router.get("/experiments", response_model=List[Experiment])
async def get_experiments(status: Optional[str] = None):
    """Get all experiments, optionally filtered by status"""
    return ExperimentService.get_experiments(status)


@router.get("/experiments/{experiment_id}", response_model=Experiment)
async def get_experiment(experiment_id: int):
    """Get an experiment by ID"""
    experiment = ExperimentService.get_experiment(experiment_id)
    if experiment:
        return experiment
    raise HTTPException(status_code=404, detail="Experiment not found")


@router.put("/experiments/{experiment_id}", response_model=Experiment)
async def update_experiment(experiment_id: int, update: ExperimentUpdate):
    """Update an experiment"""
    success = ExperimentService.update_experiment(experiment_id, update)
    if success:
        updated = ExperimentService.get_experiment(experiment_id)
        if updated:
            return updated
    raise HTTPException(status_code=500, detail="Failed to update experiment")


@router.delete("/experiments/{experiment_id}")
async def delete_experiment(experiment_id: int):
    """Delete an experiment"""
    success = ExperimentService.delete_experiment(experiment_id)
    if success:
        return {"message": "Experiment deleted"}
    raise HTTPException(status_code=500, detail="Failed to delete experiment")


# Snippet/Template Builder Endpoints

@router.post("/snippets", response_model=Snippet)
async def create_snippet(snippet: SnippetCreate):
    """Create a new snippet"""
    snippet_id = SnippetService.create_snippet(snippet)
    if snippet_id:
        created = SnippetService.get_snippet(snippet_id)
        if created:
            return created
    raise HTTPException(status_code=500, detail="Failed to create snippet")


@router.get("/snippets", response_model=List[Snippet])
async def get_snippets(category: Optional[str] = None):
    """Get all snippets, optionally filtered by category"""
    return SnippetService.get_snippets(category)


@router.get("/snippets/{snippet_id}", response_model=Snippet)
async def get_snippet(snippet_id: int):
    """Get a snippet by ID"""
    snippet = SnippetService.get_snippet(snippet_id)
    if snippet:
        return snippet
    raise HTTPException(status_code=404, detail="Snippet not found")


@router.put("/snippets/{snippet_id}", response_model=Snippet)
async def update_snippet(snippet_id: int, update: SnippetUpdate):
    """Update a snippet"""
    success = SnippetService.update_snippet(snippet_id, update)
    if success:
        updated = SnippetService.get_snippet(snippet_id)
        if updated:
            return updated
    raise HTTPException(status_code=500, detail="Failed to update snippet")


@router.delete("/snippets/{snippet_id}")
async def delete_snippet(snippet_id: int):
    """Delete a snippet"""
    success = SnippetService.delete_snippet(snippet_id)
    if success:
        return {"message": "Snippet deleted"}
    raise HTTPException(status_code=500, detail="Failed to delete snippet")


@router.post("/snippets/render", response_model=SnippetRenderResponse)
async def render_snippet(request: SnippetRenderRequest):
    """Render a snippet with placeholder values"""
    snippet = SnippetService.get_snippet(request.snippet_id)
    if not snippet:
        raise HTTPException(status_code=404, detail="Snippet not found")

    rendered = SnippetService.render_snippet(snippet.body, request.values)
    return SnippetRenderResponse(
        rendered_body=rendered,
        snippet_title=snippet.title
    )
