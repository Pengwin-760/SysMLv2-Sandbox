"""
Workspace file management service
"""
from pathlib import Path
from typing import Optional
from datetime import datetime
import shutil

from ..core.config import settings
from ..core.logging import logger
from ..models.file_models import FileInfo

class WorkspaceService:
    """Manages workspace files and directories"""

    def __init__(self):
        self.workspace_root = settings.workspace_user

    def _validate_path(self, relative_path: str) -> Path:
        """
        Validate path and prevent directory traversal

        Args:
            relative_path: Relative path from workspace root

        Returns:
            Resolved absolute path

        Raises:
            ValueError: If path is invalid or attempts traversal
        """
        # Remove leading slash
        relative_path = relative_path.lstrip('/')

        # Resolve full path
        full_path = (self.workspace_root / relative_path).resolve()

        # Ensure path is within workspace
        if not str(full_path).startswith(str(self.workspace_root)):
            raise ValueError(f"Path traversal detected: {relative_path}")

        return full_path

    def list_files(self, directory: str = "") -> list[FileInfo]:
        """
        List files in a directory

        Args:
            directory: Relative directory path

        Returns:
            List of FileInfo objects
        """
        dir_path = self._validate_path(directory)

        if not dir_path.exists():
            raise FileNotFoundError(f"Directory not found: {directory}")

        if not dir_path.is_dir():
            raise ValueError(f"Not a directory: {directory}")

        files = []

        for item in sorted(dir_path.iterdir()):
            try:
                stat = item.stat()
                files.append(FileInfo(
                    name=item.name,
                    path=str(item.relative_to(self.workspace_root)),
                    is_directory=item.is_dir(),
                    size=stat.st_size if item.is_file() else None,
                    modified=datetime.fromtimestamp(stat.st_mtime),
                    extension=item.suffix if item.is_file() else None
                ))
            except Exception as e:
                logger.warning(f"Error reading file info for {item}: {e}")

        return files

    def read_file(self, file_path: str) -> tuple[str, int, datetime]:
        """
        Read file content

        Args:
            file_path: Relative file path

        Returns:
            Tuple of (content, size, modified_time)
        """
        full_path = self._validate_path(file_path)

        if not full_path.exists():
            raise FileNotFoundError(f"File not found: {file_path}")

        if not full_path.is_file():
            raise ValueError(f"Not a file: {file_path}")

        # Check file size
        size = full_path.stat().st_size
        max_size = settings.max_file_size_mb * 1024 * 1024

        if size > max_size:
            raise ValueError(f"File too large: {size} bytes (max: {max_size})")

        # Read content
        content = full_path.read_text(encoding='utf-8')
        modified = datetime.fromtimestamp(full_path.stat().st_mtime)

        logger.info(f"Read file: {file_path} ({size} bytes)")

        return content, size, modified

    def save_file(self, file_path: str, content: str) -> tuple[str, int]:
        """
        Save file content

        Args:
            file_path: Relative file path
            content: File content

        Returns:
            Tuple of (path, size)
        """
        full_path = self._validate_path(file_path)

        # Check extension
        if full_path.suffix not in settings.allowed_extensions:
            raise ValueError(f"File extension not allowed: {full_path.suffix}")

        # Create parent directories
        full_path.parent.mkdir(parents=True, exist_ok=True)

        # Write content
        full_path.write_text(content, encoding='utf-8')
        size = full_path.stat().st_size

        logger.info(f"Saved file: {file_path} ({size} bytes)")

        return str(full_path.relative_to(self.workspace_root)), size

    def create_file(self, file_path: str, content: str = "") -> str:
        """
        Create a new file

        Args:
            file_path: Relative file path
            content: Initial content

        Returns:
            Created file path
        """
        full_path = self._validate_path(file_path)

        if full_path.exists():
            raise FileExistsError(f"File already exists: {file_path}")

        # Check extension
        if full_path.suffix not in settings.allowed_extensions:
            raise ValueError(f"File extension not allowed: {full_path.suffix}")

        # Create parent directories
        full_path.parent.mkdir(parents=True, exist_ok=True)

        # Create file
        full_path.write_text(content, encoding='utf-8')

        logger.info(f"Created file: {file_path}")

        return str(full_path.relative_to(self.workspace_root))

    def create_directory(self, dir_path: str) -> str:
        """
        Create a new directory

        Args:
            dir_path: Relative directory path

        Returns:
            Created directory path
        """
        full_path = self._validate_path(dir_path)

        if full_path.exists():
            raise FileExistsError(f"Directory already exists: {dir_path}")

        full_path.mkdir(parents=True, exist_ok=True)

        logger.info(f"Created directory: {dir_path}")

        return str(full_path.relative_to(self.workspace_root))

    def rename(self, old_path: str, new_path: str) -> tuple[str, str]:
        """
        Rename file or directory

        Args:
            old_path: Current relative path
            new_path: New relative path

        Returns:
            Tuple of (old_path, new_path)
        """
        old_full = self._validate_path(old_path)
        new_full = self._validate_path(new_path)

        if not old_full.exists():
            raise FileNotFoundError(f"Path not found: {old_path}")

        if new_full.exists():
            raise FileExistsError(f"Path already exists: {new_path}")

        old_full.rename(new_full)

        logger.info(f"Renamed: {old_path} -> {new_path}")

        return old_path, new_path

    def delete(self, file_path: str) -> str:
        """
        Delete file or directory

        Args:
            file_path: Relative path to delete

        Returns:
            Deleted path
        """
        full_path = self._validate_path(file_path)

        if not full_path.exists():
            raise FileNotFoundError(f"Path not found: {file_path}")

        if full_path.is_dir():
            shutil.rmtree(full_path)
            logger.info(f"Deleted directory: {file_path}")
        else:
            full_path.unlink()
            logger.info(f"Deleted file: {file_path}")

        return file_path
