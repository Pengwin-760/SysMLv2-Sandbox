"""
Diagnostics service for SysML v2 content
"""
from ..models.diagnostics_models import DiagnosticMessage, DiagnosticResponse
from ..core.logging import logger

class DiagnosticsService:
    """
    Service for diagnosing SysML v2 content

    Provides basic syntax checks and warnings.
    TODO: Integrate with official SysML v2 validator when available.
    """

    def diagnose(self, content: str, file_path: str = None) -> DiagnosticResponse:
        """
        Diagnose SysML v2 content

        Args:
            content: SysML v2 content
            file_path: Optional file path for context

        Returns:
            DiagnosticResponse with messages
        """
        diagnostics = []

        # Check for empty content
        if not content.strip():
            diagnostics.append(DiagnosticMessage(
                severity="warning",
                message="Empty file",
                line=1,
                code="empty_file"
            ))

        # Check for unmatched braces
        open_braces = content.count('{')
        close_braces = content.count('}')

        if open_braces > close_braces:
            diagnostics.append(DiagnosticMessage(
                severity="error",
                message=f"Unmatched opening braces: {open_braces - close_braces} extra '{{' characters",
                code="unmatched_braces"
            ))
        elif close_braces > open_braces:
            diagnostics.append(DiagnosticMessage(
                severity="error",
                message=f"Unmatched closing braces: {close_braces - open_braces} extra '}}' characters",
                code="unmatched_braces"
            ))

        # Check for package declaration
        lines = content.split('\n')
        has_package = any('package' in line and '{' in line for line in lines)

        if not has_package and content.strip():
            diagnostics.append(DiagnosticMessage(
                severity="info",
                message="No package declaration found. Consider wrapping definitions in a package.",
                line=1,
                code="no_package"
            ))

        # Count by severity
        error_count = len([d for d in diagnostics if d.severity == "error"])
        warning_count = len([d for d in diagnostics if d.severity == "warning"])
        info_count = len([d for d in diagnostics if d.severity == "info"])

        logger.info(f"Diagnostics: {error_count} errors, {warning_count} warnings, {info_count} info")

        return DiagnosticResponse(
            diagnostics=diagnostics,
            error_count=error_count,
            warning_count=warning_count,
            info_count=info_count
        )
