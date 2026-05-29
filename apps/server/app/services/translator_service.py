"""
Translation service for parsing SysML v2 content
"""
from ..parser.lightweight_sysml_parser import LightweightSysMLParser
from ..models.translation_models import TranslateResponse
from ..core.logging import logger

class TranslatorService:
    """
    Service for translating SysML v2 content

    This uses a lightweight parser for MVP.
    TODO: Replace with official SysML v2 Pilot Implementation when available.
    """

    def __init__(self):
        self.parser = LightweightSysMLParser()

    def translate(self, content: str, include_graph: bool = True,
                 include_mermaid: bool = True) -> TranslateResponse:
        """
        Translate SysML v2 content to structured format

        Args:
            content: SysML v2 textual content
            include_graph: Include graph visualization data
            include_mermaid: Generate Mermaid diagram

        Returns:
            TranslateResponse with parsed data
        """
        logger.info("Translating SysML content...")

        # Parse content
        result = self.parser.parse(content)

        # Build response
        response = TranslateResponse(
            success=len([d for d in result["diagnostics"] if d.severity == "error"]) == 0,
            elements=result["elements"],
            outline=result["outline"],
            graph=result["graph"] if include_graph else None,
            mermaid=result["mermaid"] if include_mermaid else None,
            raw_json={
                "elements": [e.model_dump() for e in result["elements"]],
                "outline": [o.model_dump() for o in result["outline"]],
            },
            diagnostics=result["diagnostics"]
        )

        logger.info(f"Translation complete: {len(result['elements'])} elements, "
                   f"{len(result['diagnostics'])} diagnostics")

        return response
