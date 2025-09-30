from __future__ import annotations

import hashlib
import hmac
import time
from typing import Any
from urllib.parse import urlencode

import requests


class BinanceIngestor:
    """Minimal read-only Binance client tailored for balance and trade ingestion."""

    def __init__(self, api_key: str, api_secret: str, base_url: str = "https://api.binance.com") -> None:
        self.api_key = api_key
        self.api_secret = api_secret.encode()
        self.base_url = base_url

    @classmethod
    def for_account(cls, account_id: int) -> "BinanceIngestor":
        # Placeholder factory: real implementation would resolve credentials from secure storage
        return cls(api_key="demo", api_secret="demo")

    def _headers(self) -> dict[str, str]:
        return {"X-MBX-APIKEY": self.api_key}

    def _sign(self, params: dict[str, Any]) -> str:
        query_string = urlencode(params)
        signature = hmac.new(self.api_secret, query_string.encode(), hashlib.sha256).hexdigest()
        return signature

    def _get(self, path: str, params: dict[str, Any]) -> requests.Response:
        params.setdefault("timestamp", int(time.time() * 1000))
        params["signature"] = self._sign(params)
        url = f"{self.base_url}{path}"
        response = requests.get(url, params=params, headers=self._headers(), timeout=30)
        response.raise_for_status()
        return response

    def fetch_account(self) -> dict[str, Any]:
        response = self._get("/api/v3/account", {})
        return response.json()

    def fetch_trades(self, symbol: str, limit: int = 1000) -> list[dict[str, Any]]:
        response = self._get("/api/v3/myTrades", {"symbol": symbol, "limit": limit})
        return response.json()

    def fetch_withdrawals(self) -> list[dict[str, Any]]:
        response = self._get("/sapi/v1/capital/withdraw/history", {})
        return response.json()

    def fetch_deposits(self) -> list[dict[str, Any]]:
        response = self._get("/sapi/v1/capital/deposit/hisrec", {})
        return response.json()

    def sync_balances(self) -> None:
        account = self.fetch_account()
        # TODO: persist holdings and synthetic transactions based on balances
        unused = account
        _ = unused

    def sync_trades(self) -> None:
        # TODO: iterate symbols relevant to the user and persist executions
        pass
