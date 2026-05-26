# Getting started

## Install

```bash
pip install acme-sdk
```

Requires Python 3.10+.

## Authenticate

Get an API key from the [Acme dashboard](https://app.acmeworkflow.example/settings/api-keys).

```python
import os
from acme_sdk import AcmeClient

client = AcmeClient(api_key=os.environ["ACME_API_KEY"])
```

## Common operations

### List workflows

```python
result = client.workflows.list(limit=50)
for wf in result.items:
    print(wf.id, wf.name)
if result.nextCursor:
    next_page = client.workflows.list(cursor=result.nextCursor)
```

### Trigger a run

```python
run = client.workflows.trigger_run("wf_abc123", input={"userId": "user_xyz"})
print(run.id, run.status)  # "queued"
```

### Async usage

```python
import asyncio
from acme_sdk import AsyncAcmeClient

async def main():
    async with AsyncAcmeClient(api_key=os.environ["ACME_API_KEY"]) as client:
        workflows = await client.workflows.list()
        return workflows

asyncio.run(main())
```

The async client is required if you want to share an event loop with FastAPI/Starlette code.

### Error handling

```python
from acme_sdk import AcmeApiError

try:
    client.workflows.get("wf_nope")
except AcmeApiError as exc:
    if exc.status_code == 404:
        print("not found")
    else:
        raise
```

## Customization

```python
client = AcmeClient(
    api_key="...",
    base_url="https://api.staging.acmeworkflow.example/v1",
    timeout=10.0,
)
```

## Connection lifecycle

The sync client opens an httpx connection pool on init and keeps it until you call `.close()`. For short scripts, this is fine — the process exit cleans up sockets.

For long-running services, prefer:

```python
client = AcmeClient(api_key="...")
try:
    do_work(client)
finally:
    client.close()
```

The async client implements the context-manager protocol — `async with AsyncAcmeClient(...)` closes on exit.

## Async-first usage in FastAPI handlers

When using inside async handlers, ALWAYS use `AsyncAcmeClient` — calling sync `AcmeClient.request` from an async context blocks the event loop for the entire HTTP round-trip. Use `httpx`-style `async with` to manage the connection pool lifecycle correctly.
