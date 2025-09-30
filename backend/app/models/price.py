from __future__ import annotations

from datetime import datetime

from sqlalchemy import DateTime, Index, Numeric, String
from sqlalchemy.orm import Mapped, mapped_column

from app.models.base import Base


class Price(Base):
    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    asset_symbol: Mapped[str] = mapped_column(String(32), index=True)
    ts: Mapped[datetime] = mapped_column(DateTime(timezone=True), index=True)
    price_ccy: Mapped[str] = mapped_column(String(3))
    price: Mapped[float] = mapped_column(Numeric(18, 8))


Index("ix_price_asset_ts", Price.asset_symbol, Price.ts)
