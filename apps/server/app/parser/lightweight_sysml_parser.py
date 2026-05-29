"""
Lightweight SysML v2 Parser

This is a simple regex-based parser for extracting basic structure from SysML v2 files.
It does NOT provide full semantic validation or complete language support.

TODO: Replace with official SysML v2 Pilot Implementation parser when available.
"""
import re
from typing import Optional
from ..models.translation_models import (
    ModelElement,
    ModelOutlineNode,
    GraphNode,
    GraphEdge,
    GraphData,
    Diagnostic
)
from ..core.logging import logger

class LightweightSysMLParser:
    """Simple parser for SysML v2 textual notation"""

    # Regex patterns for basic SysML v2 elements
    PACKAGE_PATTERN = r'^\s*package\s+(\w+(?:::\w+)*)\s*\{'
    PART_DEF_PATTERN = r'^\s*(private\s+|protected\s+|public\s+)?part\s+def\s+(\w+)'
    PART_PATTERN = r'^\s*(private\s+|protected\s+|public\s+)?part\s+(\w+)(?:\s*:\s*(\w+))?'
    ATTRIBUTE_PATTERN = r'^\s*attribute\s+(\w+)(?:\s*:\s*(\w+))?'
    REQUIREMENT_DEF_PATTERN = r'^\s*requirement\s+def\s+(\w+)'
    REQUIREMENT_PATTERN = r'^\s*requirement\s+(?:<\'([^\']+)\'>)?\s*(\w+)(?:\s*:\s*(\w+))?'
    ACTION_DEF_PATTERN = r'^\s*action\s+def\s+(\w+)'
    ACTION_PATTERN = r'^\s*(perform\s+)?action\s+(\w+)(?:\s*:\s*(\w+))?'
    PORT_PATTERN = r'^\s*port\s+(\w+)(?:\s*:\s*(\w+))?'
    CONNECTION_PATTERN = r'^\s*(connect|bind)\s+(\w+)\s+to\s+(\w+)'
    IMPORT_PATTERN = r'^\s*(private\s+|public\s+)?import\s+([^;]+);'
    COMMENT_PATTERN = r'/\*([^*]|\*[^/])*\*/'
    DOC_PATTERN = r'^\s*doc\s+/\*'
    INTERFACE_DEF_PATTERN = r'^\s*interface\s+def\s+(\w+)'
    INTERFACE_PATTERN = r'^\s*interface\s+(\w+)(?:\s*:\s*(\w+))?'

    def __init__(self):
        self.diagnostics: list[Diagnostic] = []
        self.elements: list[ModelElement] = []
        self.current_package: Optional[str] = None
        self.nesting_level = 0
        self.line_number = 0

    def parse(self, content: str) -> dict:
        """
        Parse SysML v2 content and extract structure

        Returns:
            Dictionary with elements, outline, diagnostics
        """
        self.diagnostics = []
        self.elements = []
        self.current_package = None
        self.nesting_level = 0

        lines = content.split('\n')

        # Check for empty file
        if not content.strip():
            self.diagnostics.append(Diagnostic(
                severity="warning",
                message="Empty file",
                line=1
            ))

        # Parse line by line
        for line_num, line in enumerate(lines, 1):
            self.line_number = line_num
            self._parse_line(line)

        # Check for unmatched braces
        if self.nesting_level > 0:
            self.diagnostics.append(Diagnostic(
                severity="error",
                message=f"Unmatched opening braces (nesting level: {self.nesting_level})",
                line=len(lines)
            ))
        elif self.nesting_level < 0:
            self.diagnostics.append(Diagnostic(
                severity="error",
                message="Unmatched closing braces",
                line=self.line_number
            ))

        # Build outline
        outline = self._build_outline()

        # Build graph
        graph = self._build_graph()

        # Generate Mermaid
        mermaid = self._generate_mermaid()

        return {
            "elements": self.elements,
            "outline": outline,
            "graph": graph,
            "mermaid": mermaid,
            "diagnostics": self.diagnostics
        }

    def _parse_line(self, line: str):
        """Parse a single line"""
        stripped = line.strip()

        # Track braces for nesting
        self.nesting_level += line.count('{')
        self.nesting_level -= line.count('}')

        # Skip comments and empty lines
        if not stripped or stripped.startswith('//'):
            return

        # Package
        if match := re.match(self.PACKAGE_PATTERN, line):
            name = match.group(1)
            self.current_package = name
            self.elements.append(ModelElement(
                type="package",
                name=name,
                id=f"pkg_{name}",
                line=self.line_number
            ))
            logger.debug(f"Found package: {name}")

        # Part definition
        elif match := re.match(self.PART_DEF_PATTERN, line):
            name = match.group(2)
            self.elements.append(ModelElement(
                type="part_def",
                name=name,
                id=f"partdef_{name}",
                line=self.line_number
            ))
            logger.debug(f"Found part def: {name}")

        # Part
        elif match := re.match(self.PART_PATTERN, line):
            if 'def' not in line:  # Skip if it's a part def
                name = match.group(2)
                base_type = match.group(3)
                self.elements.append(ModelElement(
                    type="part",
                    name=name,
                    id=f"part_{name}",
                    line=self.line_number
                ))
                logger.debug(f"Found part: {name}")

        # Requirement definition
        elif match := re.match(self.REQUIREMENT_DEF_PATTERN, line):
            name = match.group(1)
            self.elements.append(ModelElement(
                type="requirement_def",
                name=name,
                id=f"reqdef_{name}",
                line=self.line_number
            ))

        # Requirement
        elif match := re.match(self.REQUIREMENT_PATTERN, line):
            req_id = match.group(1)
            name = match.group(2)
            self.elements.append(ModelElement(
                type="requirement",
                name=name,
                id=req_id or f"req_{name}",
                line=self.line_number
            ))
            logger.debug(f"Found requirement: {name} (ID: {req_id})")

        # Attribute
        elif match := re.match(self.ATTRIBUTE_PATTERN, line):
            name = match.group(1)
            attr_type = match.group(2)
            self.elements.append(ModelElement(
                type="attribute",
                name=name,
                id=f"attr_{name}",
                line=self.line_number
            ))

        # Action definition
        elif match := re.match(self.ACTION_DEF_PATTERN, line):
            name = match.group(1)
            self.elements.append(ModelElement(
                type="action_def",
                name=name,
                id=f"actiondef_{name}",
                line=self.line_number
            ))

        # Action
        elif match := re.match(self.ACTION_PATTERN, line):
            name = match.group(2)
            self.elements.append(ModelElement(
                type="action",
                name=name,
                id=f"action_{name}",
                line=self.line_number
            ))

        # Port
        elif match := re.match(self.PORT_PATTERN, line):
            name = match.group(1)
            self.elements.append(ModelElement(
                type="port",
                name=name,
                id=f"port_{name}",
                line=self.line_number
            ))

        # Connection
        elif match := re.match(self.CONNECTION_PATTERN, line):
            conn_type = match.group(1)
            source = match.group(2)
            target = match.group(3)
            self.elements.append(ModelElement(
                type="connection",
                name=f"{source}_to_{target}",
                id=f"conn_{source}_{target}",
                line=self.line_number
            ))

        # Import
        elif match := re.match(self.IMPORT_PATTERN, line):
            import_path = match.group(2).strip()
            self.elements.append(ModelElement(
                type="import",
                name=import_path,
                id=f"import_{import_path.replace('::', '_')}",
                line=self.line_number
            ))

        # Interface definition
        elif match := re.match(self.INTERFACE_DEF_PATTERN, line):
            name = match.group(1)
            self.elements.append(ModelElement(
                type="interface_def",
                name=name,
                id=f"interfacedef_{name}",
                line=self.line_number
            ))

    def _build_outline(self) -> list[ModelOutlineNode]:
        """Build hierarchical outline from elements"""
        outline = []

        # Group by package
        packages = [e for e in self.elements if e.type == "package"]

        for pkg in packages:
            pkg_node = ModelOutlineNode(
                type=pkg.type,
                name=pkg.name,
                id=pkg.id,
                line=pkg.line,
                children=[]
            )

            # Add other elements as children (simplified - not tracking nesting)
            for elem in self.elements:
                if elem.type != "package" and elem.type != "import":
                    child = ModelOutlineNode(
                        type=elem.type,
                        name=elem.name,
                        id=elem.id,
                        line=elem.line
                    )
                    pkg_node.children.append(child)

            outline.append(pkg_node)

        # If no packages, add elements at root
        if not packages:
            for elem in self.elements:
                if elem.type != "import":
                    outline.append(ModelOutlineNode(
                        type=elem.type,
                        name=elem.name,
                        id=elem.id,
                        line=elem.line
                    ))

        return outline

    def _build_graph(self) -> GraphData:
        """Build graph visualization data"""
        nodes = []
        edges = []

        for elem in self.elements:
            if elem.type in ["package", "part_def", "part", "requirement", "requirement_def", "action", "interface_def"]:
                nodes.append(GraphNode(
                    id=elem.id or f"{elem.type}_{elem.name}",
                    label=elem.name or elem.type,
                    type=elem.type,
                    group=elem.type
                ))

            # Create edges for connections
            if elem.type == "connection":
                # Parse connection details (simplified)
                if elem.name:
                    parts = elem.name.split("_to_")
                    if len(parts) == 2:
                        edges.append(GraphEdge(
                            source=f"part_{parts[0]}",
                            target=f"part_{parts[1]}",
                            label="connects",
                            type="connection"
                        ))

        return GraphData(nodes=nodes, edges=edges)

    def _generate_mermaid(self) -> str:
        """Generate Mermaid diagram"""
        lines = ["graph TD"]

        for elem in self.elements:
            if elem.type == "package":
                lines.append(f"    {elem.id}[{elem.name}]")
                lines.append(f"    style {elem.id} fill:#e1f5ff")
            elif elem.type == "part_def":
                lines.append(f"    {elem.id}[{elem.name}]")
                lines.append(f"    style {elem.id} fill:#fff4e1")
            elif elem.type == "requirement":
                lines.append(f"    {elem.id}[{elem.name}]")
                lines.append(f"    style {elem.id} fill:#f4ffe1")

        # Add edges (simplified)
        packages = [e for e in self.elements if e.type == "package"]
        if packages:
            pkg = packages[0]
            for elem in self.elements:
                if elem.type in ["part_def", "requirement"] and elem.id != pkg.id:
                    lines.append(f"    {pkg.id} --> {elem.id}")

        return "\n".join(lines)
