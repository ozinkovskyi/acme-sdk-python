"""Workflows operations — sync + async variants."""

from __future__ import annotations

from typing import TYPE_CHECKING, Any

from acme_sdk.types import Workflow, WorkflowCreate, WorkflowList, WorkflowRun

if TYPE_CHECKING:
    from acme_sdk.client import AcmeClient, AsyncAcmeClient


class WorkflowsOps:
    def __init__(self, client: "AcmeClient") -> None:
        self._client = client

    def list(self, cursor: str | None = None, limit: int = 50) -> WorkflowList:
        path = f"/workflows?limit={limit}" + (f"&cursor={cursor}" if cursor else "")
        return WorkflowList.model_validate(self._client.request("GET", path))

    def get(self, workflow_id: str) -> Workflow:
        return Workflow.model_validate(self._client.request("GET", f"/workflows/{workflow_id}"))

    def create(self, payload: WorkflowCreate) -> Workflow:
        return Workflow.model_validate(
            self._client.request("POST", "/workflows", json=payload.model_dump(exclude_none=True))
        )

    def trigger_run(self, workflow_id: str, input: dict[str, Any] | None = None) -> WorkflowRun:
        return WorkflowRun.model_validate(
            self._client.request(
                "POST", f"/workflows/{workflow_id}/runs", json={"input": input or {}}
            )
        )


class AsyncWorkflowsOps:
    def __init__(self, client: "AsyncAcmeClient") -> None:
        self._client = client

    async def list(self, cursor: str | None = None, limit: int = 50) -> WorkflowList:
        path = f"/workflows?limit={limit}" + (f"&cursor={cursor}" if cursor else "")
        return WorkflowList.model_validate(await self._client.request("GET", path))

    async def get(self, workflow_id: str) -> Workflow:
        return Workflow.model_validate(await self._client.request("GET", f"/workflows/{workflow_id}"))

    async def trigger_run(
        self, workflow_id: str, input: dict[str, Any] | None = None
    ) -> WorkflowRun:
        return WorkflowRun.model_validate(
            await self._client.request(
                "POST", f"/workflows/{workflow_id}/runs", json={"input": input or {}}
            )
        )
