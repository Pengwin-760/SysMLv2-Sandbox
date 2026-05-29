"""
Service for browsing SysML-v2-Release repository examples and libraries
"""
from pathlib import Path
from typing import Optional
import shutil

from ..core.config import settings
from ..core.logging import logger
from ..models.file_models import FileInfo
from datetime import datetime

class ReleaseRepoService:
    """Manages access to SysML-v2-Release repository"""

    def __init__(self):
        self.repo_root = settings.sysml_release_root
        self.examples_sysml = self.repo_root / "sysml" / "src" / "examples"
        self.examples_kerml = self.repo_root / "kerml" / "src" / "examples"
        self.library_path = self.repo_root / "sysml.library"

    def is_available(self) -> bool:
        """Check if repository is available"""
        return self.repo_root.exists() and self.repo_root.is_dir()

    def list_examples(self, example_type: str = "sysml") -> list[FileInfo]:
        """
        List available examples

        Args:
            example_type: "sysml" or "kerml"

        Returns:
            List of example files
        """
        if not self.is_available():
            raise FileNotFoundError("SysML-v2-Release repository not found")

        if example_type == "sysml":
            base_path = self.examples_sysml
            extension = ".sysml"
        elif example_type == "kerml":
            base_path = self.examples_kerml
            extension = ".kerml"
        else:
            raise ValueError(f"Invalid example type: {example_type}")

        if not base_path.exists():
            return []

        files = []

        # Find all example files recursively
        for file_path in base_path.rglob(f"*{extension}"):
            try:
                stat = file_path.stat()
                relative = file_path.relative_to(base_path)

                files.append(FileInfo(
                    name=file_path.name,
                    path=str(relative),
                    is_directory=False,
                    size=stat.st_size,
                    modified=datetime.fromtimestamp(stat.st_mtime),
                    extension=extension
                ))
            except Exception as e:
                logger.warning(f"Error reading example file {file_path}: {e}")

        return sorted(files, key=lambda f: f.path)

    def list_library_files(self) -> list[FileInfo]:
        """
        List library files

        Returns:
            List of library files
        """
        if not self.is_available():
            raise FileNotFoundError("SysML-v2-Release repository not found")

        if not self.library_path.exists():
            return []

        files = []

        for file_path in self.library_path.rglob("*.sysml"):
            try:
                stat = file_path.stat()
                relative = file_path.relative_to(self.library_path)

                files.append(FileInfo(
                    name=file_path.name,
                    path=str(relative),
                    is_directory=False,
                    size=stat.st_size,
                    modified=datetime.fromtimestamp(stat.st_mtime),
                    extension=".sysml"
                ))
            except Exception as e:
                logger.warning(f"Error reading library file {file_path}: {e}")

        return sorted(files, key=lambda f: f.path)

    def read_example(self, relative_path: str, example_type: str = "sysml") -> str:
        """
        Read an example file

        Args:
            relative_path: Relative path from examples directory
            example_type: "sysml" or "kerml"

        Returns:
            File content
        """
        if not self.is_available():
            raise FileNotFoundError("SysML-v2-Release repository not found")

        if example_type == "sysml":
            base_path = self.examples_sysml
        elif example_type == "kerml":
            base_path = self.examples_kerml
        else:
            raise ValueError(f"Invalid example type: {example_type}")

        file_path = (base_path / relative_path).resolve()

        # Ensure path is within examples directory
        if not str(file_path).startswith(str(base_path)):
            raise ValueError("Path traversal detected")

        if not file_path.exists():
            raise FileNotFoundError(f"Example file not found: {relative_path}")

        content = file_path.read_text(encoding='utf-8')
        logger.info(f"Read example: {relative_path}")

        return content

    def read_library_file(self, relative_path: str) -> str:
        """
        Read a library file

        Args:
            relative_path: Relative path from library directory

        Returns:
            File content
        """
        if not self.is_available():
            raise FileNotFoundError("SysML-v2-Release repository not found")

        file_path = (self.library_path / relative_path).resolve()

        # Ensure path is within library directory
        if not str(file_path).startswith(str(self.library_path)):
            raise ValueError("Path traversal detected")

        if not file_path.exists():
            raise FileNotFoundError(f"Library file not found: {relative_path}")

        content = file_path.read_text(encoding='utf-8')
        logger.info(f"Read library file: {relative_path}")

        return content

    def copy_to_workspace(self, source_relative: str, dest_relative: str,
                         source_type: str = "example") -> str:
        """
        Copy a file from repository to workspace

        Args:
            source_relative: Relative path in repository
            dest_relative: Relative path in workspace
            source_type: "example" or "library"

        Returns:
            Destination path
        """
        from .workspace_service import WorkspaceService
        workspace = WorkspaceService()

        # Read source content
        if source_type == "example":
            content = self.read_example(source_relative, "sysml")
        elif source_type == "library":
            content = self.read_library_file(source_relative)
        else:
            raise ValueError(f"Invalid source type: {source_type}")

        # Save to workspace
        dest_path, _ = workspace.save_file(dest_relative, content)

        logger.info(f"Copied {source_type} to workspace: {source_relative} -> {dest_relative}")

        return dest_path
