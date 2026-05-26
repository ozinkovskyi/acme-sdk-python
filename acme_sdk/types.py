"""Pydantic models matching acme-api-gateway/openapi.yaml.

Regenerated when the gateway publishes a new minor version. See
docs/typed-models.md for the regeneration workflow.
"""

from __future__ import annotations

from datetime import date, datetime
from typing import Any, Literal

from pydantic import BaseModel, ConfigDict


WorkflowStatus = Literal["draft", "active", "paused", "archived"]
RunStatus = Literal["queued", "running", "succeeded", "failed", "cancelled"]
StepType = Literal["http", "transform", "branch", "delay"]
Plan = Literal["free", "starter", "pro", "enterprise"]
SubscriptionStatus = Literal["active", "past_due", "canceled"]
InvoiceStatus = Literal["draft", "open", "paid", "void"]


class Step(BaseModel):
    model_config = ConfigDict(extra="forbid")
    type: StepType
    config: dict[str, Any]


class Workflow(BaseModel):
    id: str
    name: str
    description: str | None = None
    status: WorkflowStatus
    createdAt: datetime
    updatedAt: datetime


class WorkflowList(BaseModel):
    items: list[Workflow]
    nextCursor: str | None


class WorkflowCreate(BaseModel):
    name: str
    description: str | None = None
    steps: list[Step] | None = None


class WorkflowRun(BaseModel):
    id: str
    workflowId: str
    status: RunStatus
    startedAt: datetime
    finishedAt: datetime | None


class Subscription(BaseModel):
    id: str
    plan: Plan
    status: SubscriptionStatus
    currentPeriodEnd: datetime


class Invoice(BaseModel):
    id: str
    amountDue: int
    currency: str
    status: InvoiceStatus
    dueDate: date


class User(BaseModel):
    id: str
    email: str
    name: str
    createdAt: datetime
