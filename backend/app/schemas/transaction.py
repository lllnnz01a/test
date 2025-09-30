from __future__ import annotations

from datetime import datetime

from pydantic import BaseModel

from app.models.transaction import TransactionType


class TransactionBase(BaseModel):
    account_id: int
    ts: datetime
    amount: float
    currency: str
    description: str
    category: str | None = None
    type: TransactionType


class TransactionCreate(TransactionBase):
    raw: dict | None = None


class TransactionRead(TransactionBase):
    id: int
    hash: str
    raw: dict | None = None

    class Config:
        orm_mode = True
