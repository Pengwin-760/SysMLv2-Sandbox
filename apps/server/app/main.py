"""
Main FastAPI application for SysML v2 Sandbox
"""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .core.config import settings
from .core.logging import logger
from .api import files, examples, translate, lab
from .db.database import initialize_database, DB_FILE
from .db.seed_data import seed_initial_data

# Create FastAPI app
app = FastAPI(
    title=settings.api_title,
    version=settings.api_version,
    description=settings.api_description
)

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(files.router)
app.include_router(examples.router)
app.include_router(translate.router)
app.include_router(lab.router)

@app.get("/")
async def root():
    """Root endpoint"""
    return {
        "message": "SysML v2 Sandbox API",
        "version": settings.api_version,
        "docs": "/docs"
    }

@app.get("/health")
async def health():
    """Health check endpoint"""
    from .services.release_repo_service import ReleaseRepoService
    repo = ReleaseRepoService()

    return {
        "status": "healthy",
        "workspace_root": str(settings.workspace_root),
        "sysml_release_available": repo.is_available()
    }

@app.on_event("startup")
async def startup_event():
    """Startup event"""
    logger.info("Starting SysML v2 Sandbox API...")
    logger.info(f"Workspace root: {settings.workspace_root}")
    logger.info(f"SysML Release root: {settings.sysml_release_root}")

    # Initialize Evaluation Lab database
    if not DB_FILE.exists():
        logger.info("Database not found, creating and seeding...")
        initialize_database()
        seed_initial_data()
    else:
        logger.info(f"Database exists at: {DB_FILE}")

@app.on_event("shutdown")
async def shutdown_event():
    """Shutdown event"""
    logger.info("Shutting down SysML v2 Sandbox API...")
