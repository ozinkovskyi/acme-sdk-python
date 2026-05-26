# acme-sdk

Official Python client SDK for the [Acme Workflow](https://github.com/ozinkovskyi/acme-docs) platform.

## Installation

```bash
pip install acme-sdk
```

Requires Python 3.10+.

## Quickstart

```python
from acme_sdk import AcmeClient

client = AcmeClient(api_key="ACK_xxx")

workflows = client.workflows.list(limit=50)
for wf in workflows.items:
    print(wf.id, wf.name)

run = client.workflows.trigger_run("wf_abc123", input={"user_id": "user_xyz"})
print(run.id, run.status)
```

Async also supported:

```python
from acme_sdk import AsyncAcmeClient

async with AsyncAcmeClient(api_key="...") as client:
    workflows = await client.workflows.list()
```

## Type safety

All operations return Pydantic models matching the api-gateway's [`openapi.yaml`](https://github.com/ozinkovskyi/acme-api-gateway/blob/main/openapi.yaml).

## Docs

- [Getting started](./docs/getting-started.md)
- [Typed models](./docs/typed-models.md)

Sibling: [acme-sdk-js](https://github.com/ozinkovskyi/acme-sdk-js) — same surface, TypeScript.
