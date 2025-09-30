from __future__ import annotations

from celery import Celery

from app.core.config import get_settings

settings = get_settings()

celery_app = Celery(
    "wealth_hub",
    broker=str(settings.celery_broker_url),
    backend=str(settings.celery_result_backend),
)

celery_app.conf.task_routes = {"app.tasks.*": {"queue": "default"}}
celery_app.autodiscover_tasks(["app.tasks"])
