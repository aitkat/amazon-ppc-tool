from __future__ import annotations

from sqlalchemy import text

from amazon_ppc_tool.core.db import SessionLocal


VALID_ACTIONS = {"accept", "reject", "snooze", "done", "false_positive"}


def apply_recommendation_action(recommendation_id: int, action: str, note: str = "") -> None:
    if action not in VALID_ACTIONS:
        raise ValueError(f"Invalid action: {action}")

    status_map = {
        "accept": "In progress",
        "reject": "Skipped",
        "snooze": "Snoozed",
        "done": "Done",
        "false_positive": "False positive",
    }

    with SessionLocal() as db:
        db.execute(
            text("INSERT INTO recommendation_actions (recommendation_id, action, note) VALUES (:recommendation_id, :action, :note)"),
            {"recommendation_id": recommendation_id, "action": action, "note": note},
        )
        db.execute(
            text("UPDATE recommendations SET status = :status WHERE id = :id"),
            {"status": status_map[action], "id": recommendation_id},
        )
        db.commit()
