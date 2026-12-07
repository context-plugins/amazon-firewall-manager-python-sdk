from __future__ import annotations

from uuid import UUID, uuid4

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_empty_response,
    empty_response,
    param,
    unwrap,
)
from ..errors.list_member_accounts_error import ListMemberAccountsErrorBody, list_member_accounts_error_mapper
from ..models.enums.x_amz_target_firewall_management_service_member_accounts_api import (
    XAmzTargetFirewallManagementServiceMemberAccountsApiOrStr,
)
from ..server.server import Server


class MemberAccounts:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = MemberAccountsWithRawResponse(client, server, auth)

    def list_member_accounts(
        self,
        x_amz_target: XAmzTargetFirewallManagementServiceMemberAccountsApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns a MemberAccounts object that lists the member accounts in the administrator's Amazon Web Services
        organization. Either an Firewall Manager administrator or the organization's management account can make this
        request.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalErrorException; ResourceNotFoundException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_member_accounts(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> MemberAccountsWithRawResponse:
        return self._with_raw_response


class AsyncMemberAccounts:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncMemberAccountsWithRawResponse(client, server, auth)

    async def list_member_accounts(
        self,
        x_amz_target: XAmzTargetFirewallManagementServiceMemberAccountsApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns a MemberAccounts object that lists the member accounts in the administrator's Amazon Web Services
        organization. Either an Firewall Manager administrator or the organization's management account can make this
        request.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalErrorException; ResourceNotFoundException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.list_member_accounts(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncMemberAccountsWithRawResponse:
        return self._with_raw_response


class MemberAccountsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def list_member_accounts(
        self,
        x_amz_target: XAmzTargetFirewallManagementServiceMemberAccountsApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListMemberAccountsErrorBody]:
        """Returns a MemberAccounts object that lists the member accounts in the administrator's Amazon Web Services
        organization. Either an Firewall Manager administrator or the organization's management account can make this
        request.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListMemberAccounts"),
            headers=[
                param[XAmzTargetFirewallManagementServiceMemberAccountsApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_member_accounts_error_mapper,
            request_options=request_options,
        )


class AsyncMemberAccountsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def list_member_accounts(
        self,
        x_amz_target: XAmzTargetFirewallManagementServiceMemberAccountsApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListMemberAccountsErrorBody]:
        """Returns a MemberAccounts object that lists the member accounts in the administrator's Amazon Web Services
        organization. Either an Firewall Manager administrator or the organization's management account can make this
        request.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListMemberAccounts"),
            headers=[
                param[XAmzTargetFirewallManagementServiceMemberAccountsApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_member_accounts_error_mapper,
            request_options=request_options,
        )
