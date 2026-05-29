"""
Experiment tracker service
"""
from typing import List, Optional
from ..db.database import get_db
from ..models.experiment_models import Experiment, ExperimentCreate, ExperimentUpdate
import logging

logger = logging.getLogger(__name__)


class ExperimentService:
    """Service for managing experiments"""

    @staticmethod
    def create_experiment(experiment: ExperimentCreate) -> Optional[int]:
        """Create a new experiment"""
        try:
            with get_db() as conn:
                cursor = conn.execute(
                    """INSERT INTO experiments (title, goal, sysml_file_paths, result_status,
                                              what_worked, issues_found, questions_for_team, next_steps)
                       VALUES (?, ?, ?, ?, ?, ?, ?, ?)""",
                    (experiment.title, experiment.goal, experiment.sysml_file_paths, experiment.result_status,
                     experiment.what_worked, experiment.issues_found, experiment.questions_for_team, experiment.next_steps)
                )
                return cursor.lastrowid
        except Exception as e:
            logger.error(f"Failed to create experiment: {e}")
            return None

    @staticmethod
    def get_experiments(status: Optional[str] = None) -> List[Experiment]:
        """Get all experiments, optionally filtered by status"""
        try:
            with get_db() as conn:
                if status:
                    rows = conn.execute(
                        "SELECT * FROM experiments WHERE result_status = ? ORDER BY created_at DESC",
                        (status,)
                    ).fetchall()
                else:
                    rows = conn.execute("SELECT * FROM experiments ORDER BY created_at DESC").fetchall()

                return [Experiment(**dict(row)) for row in rows]
        except Exception as e:
            logger.error(f"Failed to get experiments: {e}")
            return []

    @staticmethod
    def get_experiment(experiment_id: int) -> Optional[Experiment]:
        """Get a single experiment by ID"""
        try:
            with get_db() as conn:
                row = conn.execute("SELECT * FROM experiments WHERE id = ?", (experiment_id,)).fetchone()
                return Experiment(**dict(row)) if row else None
        except Exception as e:
            logger.error(f"Failed to get experiment: {e}")
            return None

    @staticmethod
    def update_experiment(experiment_id: int, update: ExperimentUpdate) -> bool:
        """Update an experiment"""
        try:
            update_data = {k: v for k, v in update.dict().items() if v is not None}
            if not update_data:
                return True

            set_clause = ", ".join([f"{k} = ?" for k in update_data.keys()])
            values = list(update_data.values())
            values.append(experiment_id)

            with get_db() as conn:
                conn.execute(
                    f"UPDATE experiments SET {set_clause}, updated_at = CURRENT_TIMESTAMP WHERE id = ?",
                    values
                )
                return True
        except Exception as e:
            logger.error(f"Failed to update experiment: {e}")
            return False

    @staticmethod
    def delete_experiment(experiment_id: int) -> bool:
        """Delete an experiment"""
        try:
            with get_db() as conn:
                conn.execute("DELETE FROM experiments WHERE id = ?", (experiment_id,))
                return True
        except Exception as e:
            logger.error(f"Failed to delete experiment: {e}")
            return False
