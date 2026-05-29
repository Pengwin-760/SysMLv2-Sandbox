"""
Core configuration for SysML v2 Sandbox API
"""
from pathlib import Path
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    """Application settings"""

    # API settings
    api_title: str = "SysML v2 Sandbox API"
    api_version: str = "0.1.0"
    api_description: str = "REST API for SysML v2 textual modeling sandbox"

    # CORS settings
    cors_origins: list[str] = ["http://localhost:3000", "http://localhost:5173"]

    # File paths
    project_root: Path = Path(__file__).parent.parent.parent.parent.parent
    workspace_root: Path = project_root / "workspace"
    workspace_user: Path = workspace_root / "user"
    workspace_examples: Path = workspace_root / "examples"
    external_root: Path = project_root / "external"
    sysml_release_root: Path = external_root / "SysML-v2-Release"

    # File handling
    max_file_size_mb: int = 10
    allowed_extensions: set[str] = {".sysml", ".kerml", ".txt", ".md"}

    # Logging
    log_level: str = "INFO"

    class Config:
        env_prefix = "SYSML_"
        case_sensitive = False

settings = Settings()

# Ensure workspace directories exist
settings.workspace_user.mkdir(parents=True, exist_ok=True)
settings.workspace_examples.mkdir(parents=True, exist_ok=True)
