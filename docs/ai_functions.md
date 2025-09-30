# AI Function Catalog

| Function | Purpose | Primary Data Sources | Notes |
| --- | --- | --- | --- |
| `get_balance(account_id: Optional[int])` | Aggregate balances per currency across all or single account. | `accounts` table | Returns totals grouped by currency with generated timestamp. |
| `get_expenses(start_date: date, end_date: date, category: Optional[str])` | Compute expenses for timeframe, optionally filtered by category. | `transactions` table | Uses negative amounts as spend, ready for budgeting prompts. |
| `get_pnl(account_id: Optional[int])` | Summarize income vs expense for realized P&L. | `transactions` table | Placeholder for realised/unrealised split. |
| `get_allocation()` | Build holding allocation map by asset. | `holdings` table | Merges with price service for fiat view in future iterations. |
| `run_forecast(months: int)` | Produce baseline cashflow or net worth projection. | Aggregated DuckDB snapshots | Hook for Prophet/ARIMA when data volume increases. |
| `categorize_transaction(tx_id: int)` | Suggest category for a single transaction. | `transactions` table + ML features | Exposed to UI for manual review. |
| `generate_goal_summary(goal_id: int)` | Summarize progress for savings goals. | `goals`, `transactions`, `holdings` | Useful for AI-driven alerts. |
| `list_alerts()` | Return triggered thresholds/budget overshoots. | Analytics event store | Connects to notification channels (email/push). |
| `explain_variance(period: str)` | Explain drivers of change vs previous period. | Aggregated metrics | Calls templated SQL + LLM to produce narrative. |
