from __future__ import annotations

import asyncio

from sqlalchemy.ext.asyncio import AsyncEngine

from app.db.session import engine
from app.models.base import Base


async def init_models(async_engine: AsyncEngine) -> None:
    async with async_engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)


def init_db() -> None:
    asyncio.run(init_models(engine))


if __name__ == "__main__":
    init_db()
