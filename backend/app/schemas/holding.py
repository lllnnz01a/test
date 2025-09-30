from __future__ import annotations

from datetime import datetime

from pydantic import BaseModel


class HoldingBase(BaseModel):
    account_id: int
    asset_symbol: str
    quantity: float
    cost_basis_ccy: str
    cost_basis_amount: float
    source: str


class HoldingCreate(HoldingBase):
    last_sync_ts: datetime | None = None


class HoldingRead(HoldingBase):
    id: int
    last_sync_ts: datetime | None = None

    class Config:
        orm_mode = True
