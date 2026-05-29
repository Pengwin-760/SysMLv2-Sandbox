"""
Workspace analysis service
"""
from pathlib import Path
from typing import Dict, Any
from ..core.config import settings
from ..services.translator_service import TranslatorService
from ..services.workspace_service import WorkspaceService
import logging

logger = logging.getLogger(__name__)


class WorkspaceAnalysisService:
    """Service for analyzing workspace files and generating metrics"""

    @staticmethod
    def get_workspace_summary() -> Dict[str, Any]:
        """Get summary statistics for the workspace"""
        try:
            workspace = WorkspaceService()
            file_list = workspace.list_files(directory="")

            sysml_files = [f for f in file_list.files if not f.is_directory and f.extension == '.sysml']
            kerml_files = [f for f in file_list.files if not f.is_directory and f.extension == '.kerml']

            packages_count = 0
            parts_count = 0
            requirements_count = 0
            connections_count = 0
            actions_count = 0

            translator = TranslatorService()
            for file in sysml_files:
                try:
                    content = workspace.read_file(file.path)
                    result = translator.parse_content(content, include_graph=False)
                    for element in result.elements:
                        if element.type == 'package':
                            packages_count += 1
                        elif element.type in ['part', 'part_def']:
                            parts_count += 1
                        elif element.type in ['requirement', 'requirement_def']:
                            requirements_count += 1
                        elif element.type == 'connection':
                            connections_count += 1
                        elif element.type in ['action', 'action_def']:
                            actions_count += 1
                except Exception as e:
                    logger.warning(f"Failed to parse {file.path}: {e}")

            return {
                'total_files': len(sysml_files) + len(kerml_files),
                'sysml_files': len(sysml_files),
                'kerml_files': len(kerml_files),
                'packages': packages_count,
                'parts': parts_count,
                'requirements': requirements_count,
                'connections': connections_count,
                'actions': actions_count
            }
        except Exception as e:
            logger.error(f"Failed to get workspace summary: {e}")
            return {
                'total_files': 0,
                'sysml_files': 0,
                'kerml_files': 0,
                'packages': 0,
                'parts': 0,
                'requirements': 0,
                'connections': 0,
                'actions': 0
            }

    @staticmethod
    def get_complexity_metrics() -> Dict[str, Any]:
        """Get approximate complexity metrics (lightweight)"""
        summary = WorkspaceAnalysisService.get_workspace_summary()

        complexity_score = (
            summary['packages'] * 1 +
            summary['parts'] * 2 +
            summary['requirements'] * 2 +
            summary['connections'] * 3 +
            summary['actions'] * 2
        )

        return {
            'complexity_score': complexity_score,
            'interpretation': 'approximate' if complexity_score > 0 else 'no content',
            'note': 'Based on lightweight parser. Use official SysML v2 tooling for accurate analysis.'
        }
