from __future__ import annotations

import hashlib
import io
from dataclasses import dataclass
from typing import Any

import pandas as pd

from app.schemas.transaction import TransactionCreate


@dataclass
class CsvMapping:
    date: str
    description: str
    amount: str
    currency: str | None = None
    type: str | None = None


class CsvUploadService:
    """Convert uploaded CSV bank statements into normalized transactions."""

    def __init__(self, mapping: CsvMapping | None = None) -> None:
        self.mapping = mapping or CsvMapping(
            date="Date", description="Description", amount="Amount", currency="Currency"
        )

    def parse(self, content: bytes, account_id: int) -> list[TransactionCreate]:
        df = pd.read_csv(io.BytesIO(content))
        df = df.rename(
            columns={
                self.mapping.date: "ts",
                self.mapping.description: "description",
                self.mapping.amount: "amount",
                (self.mapping.currency or "Currency"): "currency",
            }
        )
        transactions: list[TransactionCreate] = []
        for _, row in df.iterrows():
            tx = TransactionCreate(
                account_id=account_id,
                ts=pd.to_datetime(row["ts"], utc=True),
                amount=float(row["amount"]),
                currency=str(row.get("currency", "EUR")),
                description=str(row["description"]),
                category=None,
                type="expense" if float(row["amount"]) < 0 else "income",
                raw=row.to_dict(),
            )
            transactions.append(tx)
        return transactions

    @staticmethod
    def hash_transaction(tx: TransactionCreate) -> str:
        payload = f"{tx.account_id}|{tx.ts.isoformat()}|{tx.amount}|{tx.currency}|{tx.description}"
        return hashlib.sha256(payload.encode()).hexdigest()

    def normalize(self, transactions: list[TransactionCreate]) -> list[dict[str, Any]]:
        normalized: list[dict[str, Any]] = []
        for tx in transactions:
            normalized.append({
                **tx.model_dump(),
                "hash": self.hash_transaction(tx),
            })
        return normalized
