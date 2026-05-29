"""
Event logging and metrics service
"""
import json
from datetime import datetime, timedelta
from typing import List, Optional, Dict, Any
from ..db.database import get_db
from ..models.event_models import Event, EventResponse, SessionMetrics, DiagnosticsAnalytics
import logging

logger = logging.getLogger(__name__)


class EventService:
    """Service for logging events and calculating metrics"""

    @staticmethod
    def log_event(event: Event) -> Optional[int]:
        """Log an event to the database"""
        try:
            with get_db() as conn:
                cursor = conn.execute(
                    """INSERT INTO events (event_type, file_path, payload_json)
                       VALUES (?, ?, ?)""",
                    (event.event_type, event.file_path, json.dumps(event.payload) if event.payload else None)
                )
                return cursor.lastrowid
        except Exception as e:
            logger.error(f"Failed to log event: {e}")
            return None

    @staticmethod
    def get_session_metrics(session_start: Optional[datetime] = None) -> SessionMetrics:
        """Calculate metrics for the current session"""
        if session_start is None:
            session_start = datetime.now() - timedelta(hours=8)

        try:
            with get_db() as conn:
                files_opened = conn.execute(
                    "SELECT COUNT(*) as count FROM events WHERE event_type = 'file_opened' AND timestamp >= ?",
                    (session_start,)
                ).fetchone()['count']

                files_saved = conn.execute(
                    "SELECT COUNT(*) as count FROM events WHERE event_type = 'file_saved' AND timestamp >= ?",
                    (session_start,)
                ).fetchone()['count']

                files_created = conn.execute(
                    "SELECT COUNT(*) as count FROM events WHERE event_type = 'file_created' AND timestamp >= ?",
                    (session_start,)
                ).fetchone()['count']

                translate_attempts = conn.execute(
                    "SELECT COUNT(*) as count FROM events WHERE event_type = 'translate_requested' AND timestamp >= ?",
                    (session_start,)
                ).fetchone()['count']

                diagnostics_count = conn.execute(
                    "SELECT COUNT(*) as count FROM diagnostics_history WHERE timestamp >= ?",
                    (session_start,)
                ).fetchone()['count']

                error_count = conn.execute(
                    "SELECT COUNT(*) as count FROM diagnostics_history WHERE timestamp >= ? AND severity = 'error'",
                    (session_start,)
                ).fetchone()['count']

                clean_parse_ratio = 0.0
                if translate_attempts > 0:
                    clean_parses = translate_attempts - min(error_count, translate_attempts)
                    clean_parse_ratio = clean_parses / translate_attempts

                session_duration = int((datetime.now() - session_start).total_seconds())

                return SessionMetrics(
                    session_duration_seconds=session_duration,
                    files_opened=files_opened,
                    files_saved=files_saved,
                    files_created=files_created,
                    translate_attempts=translate_attempts,
                    diagnostics_count=diagnostics_count,
                    clean_parse_ratio=round(clean_parse_ratio, 2)
                )
        except Exception as e:
            logger.error(f"Failed to get session metrics: {e}")
            return SessionMetrics(
                session_duration_seconds=0,
                files_opened=0,
                files_saved=0,
                files_created=0,
                translate_attempts=0,
                diagnostics_count=0,
                clean_parse_ratio=0.0
            )

    @staticmethod
    def log_diagnostic(file_path: str, diagnostic_type: str, severity: str, message: str, line_number: Optional[int] = None):
        """Log a diagnostic to the history"""
        try:
            with get_db() as conn:
                conn.execute(
                    """INSERT INTO diagnostics_history (file_path, diagnostic_type, severity, message, line_number)
                       VALUES (?, ?, ?, ?, ?)""",
                    (file_path, diagnostic_type, severity, message, line_number)
                )
        except Exception as e:
            logger.error(f"Failed to log diagnostic: {e}")

    @staticmethod
    def get_diagnostics_analytics() -> DiagnosticsAnalytics:
        """Get analytics for diagnostics"""
        try:
            with get_db() as conn:
                total = conn.execute("SELECT COUNT(*) as count FROM diagnostics_history").fetchone()['count']
                errors = conn.execute("SELECT COUNT(*) as count FROM diagnostics_history WHERE severity = 'error'").fetchone()['count']
                warnings = conn.execute("SELECT COUNT(*) as count FROM diagnostics_history WHERE severity = 'warning'").fetchone()['count']
                info = conn.execute("SELECT COUNT(*) as count FROM diagnostics_history WHERE severity = 'info'").fetchone()['count']

                by_file = {}
                file_rows = conn.execute(
                    "SELECT file_path, COUNT(*) as count FROM diagnostics_history GROUP BY file_path ORDER BY count DESC LIMIT 10"
                ).fetchall()
                for row in file_rows:
                    by_file[row['file_path']] = row['count']

                by_type = {}
                type_rows = conn.execute(
                    "SELECT diagnostic_type, COUNT(*) as count FROM diagnostics_history GROUP BY diagnostic_type ORDER BY count DESC LIMIT 10"
                ).fetchall()
                for row in type_rows:
                    by_type[row['diagnostic_type']] = row['count']

                most_common_issues = []
                issue_rows = conn.execute(
                    """SELECT message, severity, COUNT(*) as count
                       FROM diagnostics_history
                       GROUP BY message, severity
                       ORDER BY count DESC
                       LIMIT 5"""
                ).fetchall()
                for row in issue_rows:
                    most_common_issues.append({
                        'message': row['message'],
                        'severity': row['severity'],
                        'count': row['count']
                    })

                return DiagnosticsAnalytics(
                    total_diagnostics=total,
                    errors=errors,
                    warnings=warnings,
                    info=info,
                    by_file=by_file,
                    by_type=by_type,
                    most_common_issues=most_common_issues
                )
        except Exception as e:
            logger.error(f"Failed to get diagnostics analytics: {e}")
            return DiagnosticsAnalytics(
                total_diagnostics=0,
                errors=0,
                warnings=0,
                info=0,
                by_file={},
                by_type={},
                most_common_issues=[]
            )
