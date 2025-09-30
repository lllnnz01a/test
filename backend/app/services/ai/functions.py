from __future__ import annotations

from datetime import date, datetime
from typing import Any

from sqlalchemy import func, select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.account import Account
from app.models.holding import Holding
from app.models.transaction import Transaction, TransactionType


async def get_balance(db: AsyncSession, account_id: int | None = None) -> dict[str, Any]:
    stmt = select(Account.currency, func.sum(Account.balance))
    if account_id:
        stmt = stmt.where(Account.id == account_id)
    stmt = stmt.group_by(Account.currency)
    result = await db.execute(stmt)
    balances = {currency: float(total or 0) for currency, total in result.all()}
    return {"accounts": balances, "generated_at": datetime.utcnow().isoformat()}


async def get_expenses(
    db: AsyncSession,
    start_date: date,
    end_date: date,
    category: str | None = None,
) -> dict[str, Any]:
    stmt = select(func.sum(Transaction.amount)).where(
        Transaction.amount < 0,
        Transaction.ts >= datetime.combine(start_date, datetime.min.time()),
        Transaction.ts <= datetime.combine(end_date, datetime.max.time()),
    )
    if category:
        stmt = stmt.where(Transaction.category == category)
    result = await db.execute(stmt)
    total = result.scalar() or 0
    return {
        "amount": float(total),
        "currency": "EUR",
        "category": category,
        "start": start_date.isoformat(),
        "end": end_date.isoformat(),
    }


async def get_pnl(db: AsyncSession, account_id: int | None = None) -> dict[str, Any]:
    stmt = select(func.sum(Transaction.amount)).where(
        Transaction.type.in_([TransactionType.income, TransactionType.expense])
    )
    if account_id:
        stmt = stmt.where(Transaction.account_id == account_id)
    total = (await db.execute(stmt)).scalar() or 0
    return {"pnl": float(total)}


async def get_allocation(db: AsyncSession) -> dict[str, Any]:
    stmt = select(Holding.asset_symbol, func.sum(Holding.quantity))
    stmt = stmt.group_by(Holding.asset_symbol)
    rows = await db.execute(stmt)
    allocation = {symbol: float(quantity or 0) for symbol, quantity in rows.all()}
    return {"allocation": allocation, "generated_at": datetime.utcnow().isoformat()}


async def run_forecast(db: AsyncSession, months: int = 6) -> dict[str, Any]:
    # Placeholder forecast implementation; integrates with analytics notebooks later
    return {
        "months": months,
        "method": "baseline",
        "generated_at": datetime.utcnow().isoformat(),
    }
