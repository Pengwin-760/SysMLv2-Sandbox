"""
Database connection and utilities for SQLite
"""
import sqlite3
from pathlib import Path
from typing import Optional
from contextlib import contextmanager
from ..core.config import settings
import logging

logger = logging.getLogger(__name__)

DB_FILE = settings.workspace_root.parent / "sysmlv2_lab.db"


def get_connection() -> sqlite3.Connection:
    """Get a database connection"""
    conn = sqlite3.connect(str(DB_FILE))
    conn.row_factory = sqlite3.Row
    return conn


@contextmanager
def get_db():
    """Context manager for database connections"""
    conn = get_connection()
    try:
        yield conn
        conn.commit()
    except Exception as e:
        conn.rollback()
        logger.error(f"Database error: {e}")
        raise
    finally:
        conn.close()


def initialize_database():
    """Initialize the database schema"""
    schema_file = Path(__file__).parent / "schema.sql"

    if not schema_file.exists():
        logger.error(f"Schema file not found: {schema_file}")
        return False

    try:
        with get_db() as conn:
            with open(schema_file, 'r') as f:
                conn.executescript(f.read())

        logger.info(f"Database initialized at: {DB_FILE}")
        return True
    except Exception as e:
        logger.error(f"Failed to initialize database: {e}")
        return False


def reset_database():
    """Drop all tables and reinitialize"""
    try:
        with get_db() as conn:
            tables = ['events', 'diagnostics_history', 'patterns', 'experiments', 'snippets']
            for table in tables:
                conn.execute(f"DROP TABLE IF EXISTS {table}")

        initialize_database()
        logger.info("Database reset complete")
        return True
    except Exception as e:
        logger.error(f"Failed to reset database: {e}")
        return False
