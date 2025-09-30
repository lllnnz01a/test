# Wealth Hub MVP Architecture Plan

## Vision
Create a unified personal wealth cockpit that consolidates traditional bank accounts, crypto holdings, and alternative assets. The dashboard exposes balances, recent activity, profit and loss, allocation breakdowns, and supports budgeting plus goal tracking from day one. A natural-language assistant augments the analytics by answering free-form questions and flagging relevant events.

## Repository Layout
```
backend/           FastAPI app, SQLAlchemy models, Celery tasks
frontend/          Next.js (App Router) UI with Tailwind design system
docs/              Architecture notes, ERD, AI function catalog
docker-compose.yml Local orchestration for Postgres, Redis, API, worker, and UI
```

Back-end code follows a layered structure (`api` → `services` → `models/schemas`) so ingestion logic and analytics routines stay isolated from presentation. The frontend leans on reusable components (`KpiCard`, `AccountList`) and SWR for data fetching, making it straightforward to evolve the UX while the API stabilises.

## Stack Choice
We lead with the Python stack (FastAPI + Celery + pandas/DuckDB) for the backend because it pairs naturally with AI/analytics tooling and shortens the path to high-quality data processing. The frontend remains Next.js with Tailwind CSS for rapid UI iteration. Deployment targets a self-hostable footprint first so that sensitive financial data can stay on infrastructure the customer controls, with optional cloud services plugged in later.

## Core Services
- **Frontend**: Next.js/React, Tailwind UI kit, server-side rendering for authenticated pages, component library for charts/cards.
- **Backend API**: FastAPI layered with domain modules (identity, ingestion, analytics) and Celery workers for asynchronous sync jobs. Async SQLAlchemy 2.0 provides Postgres access via `asyncpg`.
- **Database**: PostgreSQL with normalized tables for core entities (`accounts`, `transactions`, `holdings`, etc.) and JSONB columns capturing raw payloads. Time-series indexes support account and pricing lookups.
- **File Storage**: S3-compatible bucket dedicated to uploaded statements, versioned and encrypted.
- **Authentication**: OAuth2 + PKCE with refresh tokens, optional TOTP second factor, role-based access (owner, viewer, accountant). The scaffold includes JWT token issuance and hashed credentials via `passlib`.

## Ingestion Flows
1. **PSD2/Open Banking**: Integrate with an aggregator such as TrueLayer/Tink/Fabrick. Implement consent redirect, secure storage of access/refresh tokens, and Celery-driven sync every ~6 hours hitting `/accounts` and paged `/transactions` endpoints. The `OpenBankingIngestor` stub defines the contract for provider adapters.
2. **Binance**: Use read-only API keys (IP allowlist, encrypted at rest). Pull balances, deposits/withdrawals, and trade history to reconstruct holdings and transaction events. Normalize fees and transfers between wallets. `BinanceIngestor` shows signing logic, while Celery task `sync_binance_account` wires ingestion to background processing.
3. **Manual Uploads**: Support CSV profiles (Intesa, Revolut, N26, Binance exports). Provide a "mapper studio" UI to define column mappings. For PDFs, attempt automated table extraction with a manual fallback workflow. `CsvUploadService` covers parsing, normalization, and deduplication hash generation.

## Data Model & Normalisation
- `institutions(id, name, type)` to classify providers (bank, exchange, manual).
- `accounts(id, institution_id, kind, currency, iban_or_ref, owner)` representing wallets/accounts.
- `transactions(id, account_id, ts, amount, currency, description, category, raw jsonb, hash)` capturing movements with deduplication hash.
- `holdings(id, account_id, asset_symbol, quantity, cost_basis_ccy, cost_basis_amount, source)` for position tracking.
- `prices(id, asset_symbol, ts, price_ccy, price)` to value holdings.
- `goals(id, name, target_amount, target_date, tags[])` for budgeting and savings objectives.

Deduplication relies on the transaction hash and reconciliation logic for transfers between own accounts. Categorisation combines heuristic rules and user-trained ML suggestions.

## Analytics & AI Layer
- Data warehouse layer using DuckDB over Parquet snapshots for quick ad-hoc aggregations while PostgreSQL remains the source of truth.
- Metrics: net worth, liquidity, burn rate, saving rate, realised/unrealised P&L, allocation by class. Forecasting hooks (Prophet/ARIMA) can be toggled on later.
- Function calling bridge exposing guarded routines such as `get_balance`, `get_expenses`, `get_pnl`, `get_allocation`, and `run_forecast`. The LLM receives metadata plus function schemas, never raw tables, and returns formatted answers and insights. Celery analytics task placeholders demonstrate how snapshots are queued after ingestion jobs complete.

## Security & Compliance
- End-to-end TLS, encrypted secrets managed through Vault/Doppler, and optional Postgres column encryption via pgcrypto or native TDE.
- Principle of least privilege enforced across infra and connector credentials; Binance keys wrapped with a KMS.
- Full audit trail for access and data operations.
- GDPR alignment: consent records, data minimisation, right-to-be-forgotten routines.
- Fiscal disclaimers and documentation emphasising that outputs are informational, not advisory.

## Product Surface
- **Home Dashboard**: Net worth snapshot, 7/30 day deltas, sparklines, alerts for budget breaches or unusual activity (mocked in Next.js home page).
- **Transactions Workspace**: Advanced filtering, bulk recategorisation, rule engine (e.g., "if description contains GNL -> Fuel").
- **Investments View**: Holdings table with cost basis, live valuation, realised/unrealised P&L, allocation heat map.
- **AI Console**: Chat panel to ask natural-language questions and review generated insights or recommended actions.
- **Reports & Exports**: Monthly PDF, CSV exports, accountant-ready packs, zipped statement archives.

## Delivery Timeline (10 Weeks)
1. **Weeks 1–2**: Repository scaffolding, authentication, database migrations, storage wiring, UI wireframes.
2. **Weeks 3–4**: Manual upload ingestion (CSV/PDF), Binance connector, normalisation pipeline, categorisation rules engine.
3. **Weeks 5–6**: PSD2 sandbox integration, baseline dashboards, export utilities.
4. **Week 7**: AI function calling layer, conversational UI wiring, initial alerting rules.
5. **Weeks 8–9**: Security hardening, role-based permissions, observability, automated testing.
6. **Week 10**: Fiscal estimators (FIFO/LIFO for crypto), budgeting refinements, final polish and documentation.

## Immediate Next Steps
- Expand the starter repository to cover FastAPI, Next.js, Celery, Postgres migrations, CSV ingestion endpoints, and Binance skeleton client (completed in this commit).
- Produce an ERD and AI function catalogue aligned with the schema above (see `docs/erd.md` and `docs/ai_functions.md`).
- Ship baseline CSV mappers for Intesa, Revolut, N26, and Binance exports.
- Validate local deployment scripts (Docker Compose) so the entire stack can run on self-managed infrastructure from day one.

This plan keeps the MVP focused while laying the groundwork for richer analytics, automation, and compliance features in subsequent iterations.
