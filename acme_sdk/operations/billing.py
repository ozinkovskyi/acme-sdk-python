"""Billing operations — read-only from the SDK side."""

from __future__ import annotations

from typing import TYPE_CHECKING

from acme_sdk.types import Invoice, Subscription

if TYPE_CHECKING:
    from acme_sdk.client import AcmeClient, AsyncAcmeClient


class BillingOps:
    def __init__(self, client: "AcmeClient") -> None:
        self._client = client

    def get_my_subscription(self) -> Subscription:
        return Subscription.model_validate(self._client.request("GET", "/billing/subscriptions/me"))

    def list_my_invoices(self) -> list[Invoice]:
        return [Invoice.model_validate(d) for d in self._client.request("GET", "/billing/invoices")]


class AsyncBillingOps:
    def __init__(self, client: "AsyncAcmeClient") -> None:
        self._client = client

    async def get_my_subscription(self) -> Subscription:
        return Subscription.model_validate(
            await self._client.request("GET", "/billing/subscriptions/me")
        )

    async def list_my_invoices(self) -> list[Invoice]:
        data = await self._client.request("GET", "/billing/invoices")
        return [Invoice.model_validate(d) for d in data]
