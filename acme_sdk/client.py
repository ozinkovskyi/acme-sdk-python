"""Sync + async client classes. Both share the same operations surface;
async is a strict mirror that awaits the underlying httpx calls."""

from __future__ import annotations

from typing import Any

import httpx

from acme_sdk.operations.billing import BillingOps, AsyncBillingOps
from acme_sdk.operations.users import UsersOps, AsyncUsersOps
from acme_sdk.operations.workflows import WorkflowsOps, AsyncWorkflowsOps

DEFAULT_BASE_URL = "https://api.acmeworkflow.example/v1"


class AcmeApiError(Exception):
    """Raised when the API returns a non-2xx status."""

    def __init__(self, status_code: int, response_body: str) -> None:
        super().__init__(f"Acme API error {status_code}: {response_body}")
        self.status_code = status_code
        self.response_body = response_body


class AcmeClient:
    """Synchronous Acme client."""

    def __init__(
        self,
        api_key: str,
        base_url: str = DEFAULT_BASE_URL,
        timeout: float = 30.0,
    ) -> None:
        if not api_key:
            raise ValueError("api_key is required")
        self._http = httpx.Client(
            base_url=base_url,
            timeout=timeout,
            headers={
                "Authorization": f"Bearer {api_key}",
                "User-Agent": "acme-sdk-python/2.3.2",
            },
        )
        self.workflows = WorkflowsOps(self)
        self.billing = BillingOps(self)
        self.users = UsersOps(self)

    def request(self, method: str, path: str, json: Any | None = None) -> Any:
        resp = self._http.request(method, path, json=json)
        if resp.is_error:
            raise AcmeApiError(resp.status_code, resp.text)
        return resp.json()

    def close(self) -> None:
        self._http.close()


class AsyncAcmeClient:
    """Asynchronous Acme client. Same operations surface as `AcmeClient`."""

    def __init__(
        self,
        api_key: str,
        base_url: str = DEFAULT_BASE_URL,
        timeout: float = 30.0,
    ) -> None:
        if not api_key:
            raise ValueError("api_key is required")
        self._http = httpx.AsyncClient(
            base_url=base_url,
            timeout=timeout,
            headers={
                "Authorization": f"Bearer {api_key}",
                "User-Agent": "acme-sdk-python/2.3.2",
            },
        )
        self.workflows = AsyncWorkflowsOps(self)
        self.billing = AsyncBillingOps(self)
        self.users = AsyncUsersOps(self)

    async def request(self, method: str, path: str, json: Any | None = None) -> Any:
        resp = await self._http.request(method, path, json=json)
        if resp.is_error:
            raise AcmeApiError(resp.status_code, resp.text)
        return resp.json()

    async def __aenter__(self) -> "AsyncAcmeClient":
        return self

    async def __aexit__(self, *_exc: Any) -> None:
        await self._http.aclose()
