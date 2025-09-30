# Wealth Hub Starter

This repository bootstraps the MVP stack for a unified wealth dashboard that aggregates banking (PSD2), crypto (Binance), and manual assets with an AI insight layer.

## Stack Overview
- **Backend**: FastAPI, async SQLAlchemy, Celery, PostgreSQL
- **Frontend**: Next.js (App Router), Tailwind CSS, SWR
- **Infrastructure**: Docker Compose orchestrating Postgres, Redis, API, worker, and web app

## Getting Started
1. Copy the backend environment template and set a secure `SECRET_KEY`:
   ```bash
   cp backend/.env.example backend/.env
   ```
2. Launch the stack locally:
   ```bash
   docker compose up --build
   ```
3. Access the services:
   - FastAPI docs: http://localhost:8000/docs
   - Next.js frontend: http://localhost:3000

## Key Features in This Starter
- JWT-based authentication with hashed credentials and `/auth/register`, `/auth/token`, `/auth/me` endpoints.
- SQLAlchemy models covering institutions, accounts, transactions, holdings, prices, and goals (see [`docs/erd.md`](docs/erd.md)).
- CSV ingestion service (`CsvUploadService`) and upload endpoint for manual statement imports.
- Binance API skeleton with signed requests and Celery tasks for asynchronous syncs.
- AI function stubs (balance, expenses, P&L, allocation, forecast) ready for LLM function-calling (catalogued in [`docs/ai_functions.md`](docs/ai_functions.md)).
- Tailwind-based dashboard shell showcasing KPI cards, account list, and placeholders for charts/chat.

## Next Steps
- Implement persistence for ingestion services (bulk upserts, deduplication, reconciliation between accounts).
- Wire PSD2 aggregator adapter to `OpenBankingIngestor` and store access/refresh tokens securely.
- Add automated testing (pytest, frontend linting) and CI workflows.
- Extend the AI layer with prompt templates, guardrails, and evaluation harness.

## License
MIT
