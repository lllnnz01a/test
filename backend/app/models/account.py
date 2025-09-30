from __future__ import annotations

from datetime import datetime
from enum import Enum

from sqlalchemy import DateTime, Enum as SQLEnum, ForeignKey, Numeric, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models.base import Base
from app.models.institution import Institution
from app.models.user import User


class AccountKind(str, Enum):
    current = "current"
    savings = "savings"
    investment = "investment"
    crypto = "crypto"
    credit = "credit"


class Account(Base):
    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    institution_id: Mapped[int] = mapped_column(ForeignKey("institution.id"), nullable=False)
    owner_id: Mapped[int] = mapped_column(ForeignKey("user.id"), nullable=False)
    kind: Mapped[AccountKind] = mapped_column(SQLEnum(AccountKind), nullable=False)
    currency: Mapped[str] = mapped_column(String(3), nullable=False)
    iban_or_ref: Mapped[str | None] = mapped_column(String(64))
    display_name: Mapped[str | None] = mapped_column(String(255))
    balance: Mapped[float] = mapped_column(Numeric(18, 2), default=0)
    last_sync_ts: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))

    institution: Mapped[Institution] = relationship(back_populates="accounts")
    owner: Mapped[User] = relationship(back_populates="accounts")
    transactions: Mapped[list["Transaction"]] = relationship(back_populates="account")
    holdings: Mapped[list["Holding"]] = relationship(back_populates="account")
