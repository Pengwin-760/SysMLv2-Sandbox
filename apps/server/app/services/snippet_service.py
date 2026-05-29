"""
Snippet/template builder service
"""
import json
import re
from typing import List, Optional, Dict
from ..db.database import get_db
from ..models.snippet_models import Snippet, SnippetCreate, SnippetUpdate
import logging

logger = logging.getLogger(__name__)


class SnippetService:
    """Service for managing snippets and rendering templates"""

    @staticmethod
    def create_snippet(snippet: SnippetCreate) -> Optional[int]:
        """Create a new snippet"""
        try:
            placeholders_json = json.dumps(snippet.placeholders) if snippet.placeholders else None

            with get_db() as conn:
                cursor = conn.execute(
                    """INSERT INTO snippets (title, category, description, body, placeholders_json, tags, source)
                       VALUES (?, ?, ?, ?, ?, ?, ?)""",
                    (snippet.title, snippet.category, snippet.description, snippet.body,
                     placeholders_json, snippet.tags, snippet.source)
                )
                return cursor.lastrowid
        except Exception as e:
            logger.error(f"Failed to create snippet: {e}")
            return None

    @staticmethod
    def get_snippets(category: Optional[str] = None) -> List[Snippet]:
        """Get all snippets, optionally filtered by category"""
        try:
            with get_db() as conn:
                if category:
                    rows = conn.execute(
                        "SELECT * FROM snippets WHERE category = ? ORDER BY created_at DESC",
                        (category,)
                    ).fetchall()
                else:
                    rows = conn.execute("SELECT * FROM snippets ORDER BY category, title").fetchall()

                snippets = []
                for row in rows:
                    data = dict(row)
                    if data['placeholders_json']:
                        data['placeholders'] = json.loads(data['placeholders_json'])
                    else:
                        data['placeholders'] = {}
                    del data['placeholders_json']
                    snippets.append(Snippet(**data))
                return snippets
        except Exception as e:
            logger.error(f"Failed to get snippets: {e}")
            return []

    @staticmethod
    def get_snippet(snippet_id: int) -> Optional[Snippet]:
        """Get a single snippet by ID"""
        try:
            with get_db() as conn:
                row = conn.execute("SELECT * FROM snippets WHERE id = ?", (snippet_id,)).fetchone()
                if row:
                    data = dict(row)
                    if data['placeholders_json']:
                        data['placeholders'] = json.loads(data['placeholders_json'])
                    else:
                        data['placeholders'] = {}
                    del data['placeholders_json']
                    return Snippet(**data)
                return None
        except Exception as e:
            logger.error(f"Failed to get snippet: {e}")
            return None

    @staticmethod
    def update_snippet(snippet_id: int, update: SnippetUpdate) -> bool:
        """Update a snippet"""
        try:
            update_data = {k: v for k, v in update.dict().items() if v is not None}
            if not update_data:
                return True

            if 'placeholders' in update_data:
                update_data['placeholders_json'] = json.dumps(update_data.pop('placeholders'))

            set_clause = ", ".join([f"{k} = ?" for k in update_data.keys()])
            values = list(update_data.values())
            values.append(snippet_id)

            with get_db() as conn:
                conn.execute(
                    f"UPDATE snippets SET {set_clause}, updated_at = CURRENT_TIMESTAMP WHERE id = ?",
                    values
                )
                return True
        except Exception as e:
            logger.error(f"Failed to update snippet: {e}")
            return False

    @staticmethod
    def delete_snippet(snippet_id: int) -> bool:
        """Delete a snippet"""
        try:
            with get_db() as conn:
                conn.execute("DELETE FROM snippets WHERE id = ?", (snippet_id,))
                return True
        except Exception as e:
            logger.error(f"Failed to delete snippet: {e}")
            return False

    @staticmethod
    def render_snippet(body: str, values: Dict[str, str]) -> str:
        """Render a snippet by replacing placeholders with values"""
        rendered = body
        for key, value in values.items():
            placeholder = f"{{{{{key}}}}}"
            rendered = rendered.replace(placeholder, value)
        return rendered

    @staticmethod
    def extract_placeholders(body: str) -> List[str]:
        """Extract placeholder names from snippet body"""
        pattern = r'\{\{(\w+)\}\}'
        return list(set(re.findall(pattern, body)))
