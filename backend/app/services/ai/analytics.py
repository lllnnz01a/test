from __future__ import annotations

from datetime import datetime

from app.core.celery_app import celery_app


def enqueue_snapshot(account_id: int) -> None:
    celery_app.send_task("app.tasks.analytics.snapshot", args=[account_id])


@celery_app.task(name="app.tasks.analytics.snapshot")
def build_snapshot(account_id: int) -> dict[str, str]:
    # Placeholder analytics task to illustrate Celery integration
    generated_at = datetime.utcnow().isoformat()
    return {"account_id": str(account_id), "generated_at": generated_at}
