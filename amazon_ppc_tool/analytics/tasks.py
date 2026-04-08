from __future__ import annotations

from datetime import date, timedelta


def generate_recurring_tasks() -> list[dict[str, str]]:
    today = date.today()
    return [
        {"title": "Review top spend with zero orders", "cadence": "daily", "details": "Check urgent waste recommendations", "due_date": str(today), "status": "Open"},
        {"title": "Harvest winning search terms", "cadence": "weekly", "details": "Promote winners to exact", "due_date": str(today + timedelta(days=7)), "status": "Open"},
        {"title": "ASIN profitability review", "cadence": "monthly", "details": "Compare ACOS vs break-even ACOS", "due_date": str(today + timedelta(days=30)), "status": "Open"},
        {"title": "Strategy reset and threshold review", "cadence": "quarterly", "details": "Revalidate goals and seasonality", "due_date": str(today + timedelta(days=90)), "status": "Open"},
    ]
