"""
Pydantic models for translation and parsing
"""
from pydantic import BaseModel, Field
from typing import Optional, Literal, Any

class ModelElement(BaseModel):
    """Base model element"""
    type: str
    name: Optional[str] = None
    id: Optional[str] = None
    line: Optional[int] = None

class ModelOutlineNode(BaseModel):
    """Node in the model outline tree"""
    type: str
    name: Optional[str] = None
    id: Optional[str] = None
    line: Optional[int] = None
    children: list["ModelOutlineNode"] = []

class GraphNode(BaseModel):
    """Node for graph visualization"""
    id: str
    label: str
    type: str
    group: Optional[str] = None

class GraphEdge(BaseModel):
    """Edge for graph visualization"""
    source: str
    target: str
    label: Optional[str] = None
    type: Optional[str] = "relation"

class GraphData(BaseModel):
    """Graph visualization data"""
    nodes: list[GraphNode]
    edges: list[GraphEdge]

class TranslateRequest(BaseModel):
    """Request to translate/parse SysML text"""
    content: str = Field(..., description="SysML v2 textual content")
    include_graph: bool = Field(default=True, description="Include graph data")
    include_mermaid: bool = Field(default=True, description="Generate Mermaid diagram")

class TranslateResponse(BaseModel):
    """Response from translation/parsing"""
    success: bool
    elements: list[ModelElement]
    outline: list[ModelOutlineNode]
    graph: Optional[GraphData] = None
    mermaid: Optional[str] = None
    raw_json: dict[str, Any]
    diagnostics: list["Diagnostic"]

class Diagnostic(BaseModel):
    """Diagnostic message"""
    severity: Literal["error", "warning", "info"]
    message: str
    line: Optional[int] = None
    column: Optional[int] = None
    source: str = "lightweight_parser"

# Enable forward references
ModelOutlineNode.model_rebuild()
TranslateResponse.model_rebuild()
