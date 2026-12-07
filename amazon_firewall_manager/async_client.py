from __future__ import annotations

import os
from collections.abc import Awaitable, Callable, Sequence
from functools import cached_property
from types import TracebackType

from typing_extensions import Self

from .apis.admin_accounts import AsyncAdminAccounts
from .apis.apps_list import AsyncAppsList
from .apis.compliance import AsyncCompliance
from .apis.member_accounts import AsyncMemberAccounts
from .apis.notification_channel import AsyncNotificationChannel
from .apis.operations import AsyncOperations
from .apis.policies import AsyncPolicies
from .apis.protocols_list import AsyncProtocolsList
from .apis.resources import AsyncResources
from .auth import AsyncAuthSchemes
from .base_client import DEFAULT_TIMEOUT, BaseAmazonFirewallManagerClient
from .core import (
    OPERATING_SYSTEM,
    PYTHON_RUNTIME,
    AsyncApiKeyHeaderScheme,
    AsyncHttpClient,
    AsyncHttpx2Client,
    AsyncRawClient,
    AsyncSdkHook,
    AsyncSdkHooksDict,
    LoggingOptionsOrDict,
    RetryOptionsOrDict,
    UnconfiguredAuthScheme,
    param,
)


class AsyncAmazonFirewallManagerClient(BaseAmazonFirewallManagerClient[AsyncRawClient]):
    def __init__(
        self,
        *,
        base_url: str | None = None,
        timeout: float = DEFAULT_TIMEOUT,
        retry_options: int | RetryOptionsOrDict | None = None,
        logging_options: LoggingOptionsOrDict | None = None,
        hooks: Sequence[AsyncSdkHook] | AsyncSdkHooksDict | None = None,
        custom_async_http_client: AsyncHttpClient | None = None,
        sigv4: str | Callable[[], Awaitable[str]] | None = None,
    ) -> None:
        super().__init__(
            base_url=base_url, timeout=timeout, retry_options=retry_options, logging_options=logging_options
        )
        self._raw_client = AsyncRawClient(
            http_client=(
                custom_async_http_client if custom_async_http_client is not None else AsyncHttpx2Client(timeout=timeout)
            ),
            retry_options=self._retry_options,
            logging_options=self._logging_options,
            hooks=hooks if hooks is not None else [],
            global_headers=[
                param[str]("User-Agent", "AmazonFirewallManagerClient/0.1.0 Python"),
                param[str]("X-APIMatic-Lang", "Python"),
                param[str]("X-APIMatic-Package-Version", "0.1.0"),
                param[str]("X-APIMatic-Gen-Version", "4.0.0"),
                param[str]("X-APIMatic-OS", OPERATING_SYSTEM),
                param[str]("X-APIMatic-Runtime", PYTHON_RUNTIME),
            ],
        )
        if sigv4 is None:
            sigv4 = os.environ.get("AMAZON_FIREWALL_MANAGER_SIGV4", "").strip() or None
        self._auth = AsyncAuthSchemes(
            sigv4=(
                AsyncApiKeyHeaderScheme("Authorization", sigv4)
                if sigv4 is not None
                else UnconfiguredAuthScheme("sigv4")
            ),
        )

    @cached_property
    def admin_accounts(self) -> AsyncAdminAccounts:
        return AsyncAdminAccounts(self._raw_client, self._server, self._auth)

    @cached_property
    def apps_list(self) -> AsyncAppsList:
        return AsyncAppsList(self._raw_client, self._server, self._auth)

    @cached_property
    def compliance(self) -> AsyncCompliance:
        return AsyncCompliance(self._raw_client, self._server, self._auth)

    @cached_property
    def member_accounts(self) -> AsyncMemberAccounts:
        return AsyncMemberAccounts(self._raw_client, self._server, self._auth)

    @cached_property
    def notification_channel(self) -> AsyncNotificationChannel:
        return AsyncNotificationChannel(self._raw_client, self._server, self._auth)

    @cached_property
    def operations(self) -> AsyncOperations:
        return AsyncOperations(self._raw_client, self._server, self._auth)

    @cached_property
    def policies(self) -> AsyncPolicies:
        return AsyncPolicies(self._raw_client, self._server, self._auth)

    @cached_property
    def protocols_list(self) -> AsyncProtocolsList:
        return AsyncProtocolsList(self._raw_client, self._server, self._auth)

    @cached_property
    def resources(self) -> AsyncResources:
        return AsyncResources(self._raw_client, self._server, self._auth)

    async def aclose(self) -> None:
        await self._raw_client.http_client.aclose()

    async def __aenter__(self) -> Self:
        return self

    async def __aexit__(
        self, exc_type: type[BaseException] | None, exc: BaseException | None, exc_tb: TracebackType | None
    ) -> None:
        await self.aclose()


AsyncClient = AsyncAmazonFirewallManagerClient
