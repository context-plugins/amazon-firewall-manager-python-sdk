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
from ..errors.delete_protocols_list_error import DeleteProtocolsListErrorBody, delete_protocols_list_error_mapper
from ..errors.get_protocols_list_error import GetProtocolsListErrorBody, get_protocols_list_error_mapper
from ..errors.list_protocols_lists_error import ListProtocolsListsErrorBody, list_protocols_lists_error_mapper
from ..errors.put_protocols_list_error import PutProtocolsListErrorBody, put_protocols_list_error_mapper
from ..models.enums.x_amz_target_firewall_management_service_protocols_list_api import (
    XAmzTargetFirewallManagementServiceProtocolsListApiOrStr,
)
from ..models.enums.x_amz_target_get_protocols_list import XAmzTargetGetProtocolsListOrStr
from ..models.enums.x_amz_target_list_protocols_lists import XAmzTargetListProtocolsListsOrStr
from ..models.enums.x_amz_target_put_protocols_list import XAmzTargetPutProtocolsListOrStr
from ..server.server import Server


class ProtocolsList:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ProtocolsListWithRawResponse(client, server, auth)

    def delete_protocols_list(
        self,
        x_amz_target: XAmzTargetFirewallManagementServiceProtocolsListApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Permanently deletes an Firewall Manager protocols list.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalErrorException; InvalidOperationException; ResourceNotFoundException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.delete_protocols_list(x_amz_target, request_options=request_options))

    def get_protocols_list(
        self, x_amz_target: XAmzTargetGetProtocolsListOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Returns information about the specified Firewall Manager protocols list.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalErrorException; InvalidOperationException; ResourceNotFoundException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.get_protocols_list(x_amz_target, request_options=request_options))

    def list_protocols_lists(
        self, x_amz_target: XAmzTargetListProtocolsListsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Returns an array of ProtocolsListDataSummary objects.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalErrorException; InvalidOperationException; ResourceNotFoundException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.list_protocols_lists(x_amz_target, request_options=request_options))

    def put_protocols_list(
        self, x_amz_target: XAmzTargetPutProtocolsListOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Creates an Firewall Manager protocols list.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalErrorException; InvalidInputException; InvalidOperationException; LimitExceededException;
                ResourceNotFoundException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.put_protocols_list(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> ProtocolsListWithRawResponse:
        return self._with_raw_response


class AsyncProtocolsList:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncProtocolsListWithRawResponse(client, server, auth)

    async def delete_protocols_list(
        self,
        x_amz_target: XAmzTargetFirewallManagementServiceProtocolsListApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Permanently deletes an Firewall Manager protocols list.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalErrorException; InvalidOperationException; ResourceNotFoundException ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.delete_protocols_list(x_amz_target, request_options=request_options)
        )

    async def get_protocols_list(
        self, x_amz_target: XAmzTargetGetProtocolsListOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Returns information about the specified Firewall Manager protocols list.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalErrorException; InvalidOperationException; ResourceNotFoundException ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.get_protocols_list(x_amz_target, request_options=request_options))

    async def list_protocols_lists(
        self,
        x_amz_target: XAmzTargetListProtocolsListsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns an array of ProtocolsListDataSummary objects.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalErrorException; InvalidOperationException; ResourceNotFoundException ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.list_protocols_lists(x_amz_target, request_options=request_options))

    async def put_protocols_list(
        self, x_amz_target: XAmzTargetPutProtocolsListOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Creates an Firewall Manager protocols list.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalErrorException; InvalidInputException; InvalidOperationException; LimitExceededException;
                ResourceNotFoundException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.put_protocols_list(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncProtocolsListWithRawResponse:
        return self._with_raw_response


class ProtocolsListWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def delete_protocols_list(
        self,
        x_amz_target: XAmzTargetFirewallManagementServiceProtocolsListApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteProtocolsListErrorBody]:
        """Permanently deletes an Firewall Manager protocols list.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteProtocolsList"),
            headers=[
                param[XAmzTargetFirewallManagementServiceProtocolsListApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_protocols_list_error_mapper,
            request_options=request_options,
        )

    def get_protocols_list(
        self, x_amz_target: XAmzTargetGetProtocolsListOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetProtocolsListErrorBody]:
        """Returns information about the specified Firewall Manager protocols list.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetProtocolsList"),
            headers=[
                param[XAmzTargetGetProtocolsListOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_protocols_list_error_mapper,
            request_options=request_options,
        )

    def list_protocols_lists(
        self, x_amz_target: XAmzTargetListProtocolsListsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListProtocolsListsErrorBody]:
        """Returns an array of ProtocolsListDataSummary objects.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListProtocolsLists"),
            headers=[
                param[XAmzTargetListProtocolsListsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_protocols_lists_error_mapper,
            request_options=request_options,
        )

    def put_protocols_list(
        self, x_amz_target: XAmzTargetPutProtocolsListOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, PutProtocolsListErrorBody]:
        """Creates an Firewall Manager protocols list.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#PutProtocolsList"),
            headers=[
                param[XAmzTargetPutProtocolsListOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=put_protocols_list_error_mapper,
            request_options=request_options,
        )


class AsyncProtocolsListWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def delete_protocols_list(
        self,
        x_amz_target: XAmzTargetFirewallManagementServiceProtocolsListApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteProtocolsListErrorBody]:
        """Permanently deletes an Firewall Manager protocols list.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteProtocolsList"),
            headers=[
                param[XAmzTargetFirewallManagementServiceProtocolsListApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_protocols_list_error_mapper,
            request_options=request_options,
        )

    async def get_protocols_list(
        self, x_amz_target: XAmzTargetGetProtocolsListOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetProtocolsListErrorBody]:
        """Returns information about the specified Firewall Manager protocols list.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetProtocolsList"),
            headers=[
                param[XAmzTargetGetProtocolsListOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_protocols_list_error_mapper,
            request_options=request_options,
        )

    async def list_protocols_lists(
        self,
        x_amz_target: XAmzTargetListProtocolsListsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListProtocolsListsErrorBody]:
        """Returns an array of ProtocolsListDataSummary objects.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListProtocolsLists"),
            headers=[
                param[XAmzTargetListProtocolsListsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_protocols_lists_error_mapper,
            request_options=request_options,
        )

    async def put_protocols_list(
        self, x_amz_target: XAmzTargetPutProtocolsListOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, PutProtocolsListErrorBody]:
        """Creates an Firewall Manager protocols list.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#PutProtocolsList"),
            headers=[
                param[XAmzTargetPutProtocolsListOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=put_protocols_list_error_mapper,
            request_options=request_options,
        )
