# Typed models

All operations return Pydantic v2 models. The model definitions live in `acme_sdk/types.py` and mirror the schemas in [`acme-api-gateway/openapi.yaml`](https://github.com/ozinkovskyi/acme-api-gateway/blob/main/openapi.yaml).

## Why Pydantic models, not dicts?

- **Static typing**: `mypy` catches typos at lint time.
- **Runtime validation**: the SDK fails loudly on unexpected response shapes (e.g. when the API ships a breaking change). Better than silently returning a malformed dict that crashes 3 frames down.
- **Auto-completion**: editors show field names and types.

## When the gateway ships new fields

Pydantic v2 ignores unknown fields by default — adding a new optional field to a response WON'T break existing SDK users. They just won't see it until they upgrade the SDK.

When the gateway ships a new MINOR version with new optional fields:

1. Bump `openapi.yaml`'s referenced version in our regeneration script.
2. Run `scripts/regenerate-types.sh` (not committed yet — see roadmap).
3. New optional fields appear in `types.py` with `None` defaults.
4. Bump our minor: `acme-sdk` 2.3.0 → 2.4.0.

## Breaking changes

When the gateway ships a MAJOR version (e.g. `/v2/*`), this SDK ships a parallel major (`acme-sdk` 3.0). The v2 client targets v1 of the gateway; the v3 client targets v2. They coexist on PyPI.

## Custom model extensions

You can subclass the SDK's models to add your own validation/methods:

```python
from acme_sdk.types import Workflow
from pydantic import field_validator

class StrictWorkflow(Workflow):
    @field_validator("name")
    @classmethod
    def name_min_length(cls, v: str) -> str:
        if len(v) < 3:
            raise ValueError("name too short")
        return v
```

But: you'll need to re-parse SDK responses through your subclass. The SDK won't return your subclass automatically.
