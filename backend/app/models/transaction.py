from __future__ import annotations

from datetime import datetime
from enum import Enum

from sqlalchemy import DateTime, Enum as SQLEnum, ForeignKey, Index, Numeric, String
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models.base import Base
from app.models.account import Account


class TransactionType(str, Enum):
    income = "income"
    expense = "expense"
    transfer = "transfer"
    fee = "fee"


class Transaction(Base):
    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    account_id: Mapped[int] = mapped_column(ForeignKey("account.id"), nullable=False)
    ts: Mapped[datetime] = mapped_column(DateTime(timezone=True), index=True)
    amount: Mapped[float] = mapped_column(Numeric(18, 2))
    currency: Mapped[str] = mapped_column(String(3))
    description: Mapped[str] = mapped_column(String(512))
    category: Mapped[str | None] = mapped_column(String(64))
    type: Mapped[TransactionType] = mapped_column(SQLEnum(TransactionType))
    hash: Mapped[str] = mapped_column(String(128), unique=True)
    raw: Mapped[dict | None] = mapped_column(JSONB)

    account: Mapped[Account] = relationship(back_populates="transactions")


Index("ix_transaction_account_ts", Transaction.account_id, Transaction.ts)
