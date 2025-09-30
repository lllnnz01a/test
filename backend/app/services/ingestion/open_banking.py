from __future__ import annotations

from dataclasses import dataclass
from typing import Any


@dataclass
class OpenBankingProvider:
    name: str
    client_id: str
    client_secret: str
    base_url: str


class OpenBankingIngestor:
    """Stub for PSD2 aggregator integrations (e.g. TrueLayer, Tink)."""

    def __init__(self, provider: OpenBankingProvider) -> None:
        self.provider = provider

    def build_authorization_url(self, redirect_uri: str, scopes: list[str]) -> str:
        # TODO: delegate to provider-specific SDK
        scope_param = "+".join(scopes)
        return f"{self.provider.base_url}/authorize?client_id={self.provider.client_id}&scope={scope_param}&redirect_uri={redirect_uri}"

    def exchange_code(self, code: str) -> dict[str, Any]:
        # TODO: call provider token endpoint
        return {"access_token": "demo", "refresh_token": "demo"}

    def refresh_token(self, refresh_token: str) -> dict[str, Any]:
        # TODO: refresh access token
        return {"access_token": "demo", "refresh_token": refresh_token}

    def fetch_accounts(self, access_token: str) -> list[dict[str, Any]]:
        # TODO: call provider API for accounts
        return []

    def fetch_transactions(self, access_token: str, account_id: str) -> list[dict[str, Any]]:
        # TODO: call provider API for transactions
        return []
