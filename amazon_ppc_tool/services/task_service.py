from __future__ import annotations

from sqlalchemy import text

from amazon_ppc_tool.analytics.tasks import generate_recurring_tasks
from amazon_ppc_tool.core.db import SessionLocal


def refresh_tasks() -> int:
    tasks = generate_recurring_tasks()
    with SessionLocal() as db:
        db.execute(text("DELETE FROM tasks"))
        for task in tasks:
            db.execute(
                text("INSERT INTO tasks (title, cadence, details, due_date, status) VALUES (:title, :cadence, :details, :due_date, :status)"),
                task,
            )
        db.commit()
    return len(tasks)
