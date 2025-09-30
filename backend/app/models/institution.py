from __future__ import annotations

from enum import Enum

from sqlalchemy import Enum as SQLEnum, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models.base import Base


class InstitutionType(str, Enum):
    bank = "bank"
    exchange = "exchange"
    manual = "manual"


class Institution(Base):
    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    name: Mapped[str] = mapped_column(String(255), unique=True, nullable=False)
    type: Mapped[InstitutionType] = mapped_column(SQLEnum(InstitutionType), nullable=False)

    accounts: Mapped[list["Account"]] = relationship(back_populates="institution")
