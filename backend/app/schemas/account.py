from __future__ import annotations

from datetime import datetime

from pydantic import BaseModel

from app.models.account import AccountKind


class AccountBase(BaseModel):
    institution_id: int
    kind: AccountKind
    currency: str
    iban_or_ref: str | None = None
    display_name: str | None = None


class AccountCreate(AccountBase):
    pass


class AccountRead(AccountBase):
    id: int
    balance: float
    last_sync_ts: datetime | None = None

    class Config:
        orm_mode = True
