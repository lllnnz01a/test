from __future__ import annotations

from datetime import date

from pydantic import BaseModel


class GoalBase(BaseModel):
    name: str
    target_amount: float
    target_date: date | None = None
    tags: list[str] | None = None


class GoalCreate(GoalBase):
    pass


class GoalRead(GoalBase):
    id: int

    class Config:
        orm_mode = True
