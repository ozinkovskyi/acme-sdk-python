"""Users operations — currently just `getMe`."""

from __future__ import annotations

from typing import TYPE_CHECKING

from acme_sdk.types import User

if TYPE_CHECKING:
    from acme_sdk.client import AcmeClient, AsyncAcmeClient


class UsersOps:
    def __init__(self, client: "AcmeClient") -> None:
        self._client = client

    def get_me(self) -> User:
        return User.model_validate(self._client.request("GET", "/users/me"))


class AsyncUsersOps:
    def __init__(self, client: "AsyncAcmeClient") -> None:
        self._client = client

    async def get_me(self) -> User:
        return User.model_validate(await self._client.request("GET", "/users/me"))
