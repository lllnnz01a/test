from __future__ import annotations

from enum import Enum

from sqlalchemy import Enum as SQLEnum, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models.base import Base


class UserRole(str, Enum):
    owner = "owner"
    read_only = "read_only"
    accountant = "accountant"


class User(Base):
    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    email: Mapped[str] = mapped_column(String(255), unique=True, index=True)
    full_name: Mapped[str | None] = mapped_column(String(255))
    hashed_password: Mapped[str] = mapped_column(String(255))
    role: Mapped[UserRole] = mapped_column(SQLEnum(UserRole), default=UserRole.owner)
    totp_secret: Mapped[str | None] = mapped_column(String(32))

    accounts: Mapped[list["Account"]] = relationship(back_populates="owner")
    goals: Mapped[list["Goal"]] = relationship(back_populates="owner")
