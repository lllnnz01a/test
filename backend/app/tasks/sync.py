from __future__ import annotations

from celery import shared_task

from app.services.ai.analytics import enqueue_snapshot
from app.services.ingestion.binance import BinanceIngestor


@shared_task(name="app.tasks.sync_binance_account")
def sync_binance_account(account_id: int) -> str:
    client = BinanceIngestor.for_account(account_id)
    client.sync_balances()
    client.sync_trades()
    enqueue_snapshot(account_id)
    return f"binance-sync:{account_id}"


@shared_task(name="app.tasks.sync_open_banking_accounts")
def sync_open_banking_accounts() -> str:
    # Placeholder for PSD2 aggregator cron job
    # Would iterate over connected institutions, refresh tokens, and queue per-account sync
    return "open-banking-sync"
