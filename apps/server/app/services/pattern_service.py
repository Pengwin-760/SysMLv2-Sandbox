"""
Pattern notebook service
"""
from typing import List, Optional
from datetime import datetime
from ..db.database import get_db
from ..models.pattern_models import Pattern, PatternCreate, PatternUpdate
import logging

logger = logging.getLogger(__name__)


class PatternService:
    """Service for managing pattern notebook entries"""

    @staticmethod
    def create_pattern(pattern: PatternCreate) -> Optional[int]:
        """Create a new pattern"""
        try:
            with get_db() as conn:
                cursor = conn.execute(
                    """INSERT INTO patterns (title, category, purpose, sysml_file_path, cameo_equivalent,
                                           what_worked, what_was_confusing, questions_for_team, reusable_snippet, tags)
                       VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)""",
                    (pattern.title, pattern.category, pattern.purpose, pattern.sysml_file_path,
                     pattern.cameo_equivalent, pattern.what_worked, pattern.what_was_confusing,
                     pattern.questions_for_team, pattern.reusable_snippet, pattern.tags)
                )
                return cursor.lastrowid
        except Exception as e:
            logger.error(f"Failed to create pattern: {e}")
            return None

    @staticmethod
    def get_patterns(category: Optional[str] = None) -> List[Pattern]:
        """Get all patterns, optionally filtered by category"""
        try:
            with get_db() as conn:
                if category:
                    rows = conn.execute(
                        "SELECT * FROM patterns WHERE category = ? ORDER BY created_at DESC",
                        (category,)
                    ).fetchall()
                else:
                    rows = conn.execute("SELECT * FROM patterns ORDER BY created_at DESC").fetchall()

                return [Pattern(**dict(row)) for row in rows]
        except Exception as e:
            logger.error(f"Failed to get patterns: {e}")
            return []

    @staticmethod
    def get_pattern(pattern_id: int) -> Optional[Pattern]:
        """Get a single pattern by ID"""
        try:
            with get_db() as conn:
                row = conn.execute("SELECT * FROM patterns WHERE id = ?", (pattern_id,)).fetchone()
                return Pattern(**dict(row)) if row else None
        except Exception as e:
            logger.error(f"Failed to get pattern: {e}")
            return None

    @staticmethod
    def update_pattern(pattern_id: int, update: PatternUpdate) -> bool:
        """Update a pattern"""
        try:
            update_data = {k: v for k, v in update.dict().items() if v is not None}
            if not update_data:
                return True

            set_clause = ", ".join([f"{k} = ?" for k in update_data.keys()])
            values = list(update_data.values())
            values.append(pattern_id)

            with get_db() as conn:
                conn.execute(
                    f"UPDATE patterns SET {set_clause}, updated_at = CURRENT_TIMESTAMP WHERE id = ?",
                    values
                )
                return True
        except Exception as e:
            logger.error(f"Failed to update pattern: {e}")
            return False

    @staticmethod
    def delete_pattern(pattern_id: int) -> bool:
        """Delete a pattern"""
        try:
            with get_db() as conn:
                conn.execute("DELETE FROM patterns WHERE id = ?", (pattern_id,))
                return True
        except Exception as e:
            logger.error(f"Failed to delete pattern: {e}")
            return False
