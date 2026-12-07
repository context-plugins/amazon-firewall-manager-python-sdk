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
from ..errors.delete_apps_list_error import DeleteAppsListErrorBody, delete_apps_list_error_mapper
from ..errors.get_apps_list_error import GetAppsListErrorBody, get_apps_list_error_mapper
from ..errors.list_apps_lists_error import ListAppsListsErrorBody, list_apps_lists_error_mapper
from ..errors.put_apps_list_error import PutAppsListErrorBody, put_apps_list_error_mapper
from ..models.enums.x_amz_target_firewall_management_service_apps_list_api import (
    XAmzTargetFirewallManagementServiceAppsListApiOrStr,
)
from ..models.enums.x_amz_target_get_apps_list import XAmzTargetGetAppsListOrStr
from ..models.enums.x_amz_target_list_apps_lists import XAmzTargetListAppsListsOrStr
from ..models.enums.x_amz_target_put_apps_list import XAmzTargetPutAppsListOrStr
from ..server.server import Server


class AppsList:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = AppsListWithRawResponse(client, server, auth)

    def delete_apps_list(
        self,
        x_amz_target: XAmzTargetFirewallManagementServiceAppsListApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Permanently deletes an Firewall Manager applications list.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalErrorException; InvalidOperationException; ResourceNotFoundException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.delete_apps_list(x_amz_target, request_options=request_options))

    def get_apps_list(
        self, x_amz_target: XAmzTargetGetAppsListOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Returns information about the specified Firewall Manager applications list.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalErrorException; InvalidOperationException; ResourceNotFoundException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.get_apps_list(x_amz_target, request_options=request_options))

    def list_apps_lists(
        self, x_amz_target: XAmzTargetListAppsListsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Returns an array of AppsListDataSummary objects.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalErrorException; InvalidOperationException; LimitExceededException;
                ResourceNotFoundException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_apps_lists(x_amz_target, request_options=request_options))

    def put_apps_list(
        self, x_amz_target: XAmzTargetPutAppsListOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Creates an Firewall Manager applications list.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalErrorException; InvalidInputException; InvalidOperationException; LimitExceededException;
                ResourceNotFoundException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.put_apps_list(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AppsListWithRawResponse:
        return self._with_raw_response


class AsyncAppsList:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncAppsListWithRawResponse(client, server, auth)

    async def delete_apps_list(
        self,
        x_amz_target: XAmzTargetFirewallManagementServiceAppsListApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Permanently deletes an Firewall Manager applications list.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalErrorException; InvalidOperationException; ResourceNotFoundException ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.delete_apps_list(x_amz_target, request_options=request_options))

    async def get_apps_list(
        self, x_amz_target: XAmzTargetGetAppsListOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Returns information about the specified Firewall Manager applications list.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalErrorException; InvalidOperationException; ResourceNotFoundException ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.get_apps_list(x_amz_target, request_options=request_options))

    async def list_apps_lists(
        self, x_amz_target: XAmzTargetListAppsListsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Returns an array of AppsListDataSummary objects.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalErrorException; InvalidOperationException; LimitExceededException;
                ResourceNotFoundException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.list_apps_lists(x_amz_target, request_options=request_options))

    async def put_apps_list(
        self, x_amz_target: XAmzTargetPutAppsListOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Creates an Firewall Manager applications list.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalErrorException; InvalidInputException; InvalidOperationException; LimitExceededException;
                ResourceNotFoundException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.put_apps_list(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncAppsListWithRawResponse:
        return self._with_raw_response


class AppsListWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def delete_apps_list(
        self,
        x_amz_target: XAmzTargetFirewallManagementServiceAppsListApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteAppsListErrorBody]:
        """Permanently deletes an Firewall Manager applications list.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteAppsList"),
            headers=[
                param[XAmzTargetFirewallManagementServiceAppsListApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_apps_list_error_mapper,
            request_options=request_options,
        )

    def get_apps_list(
        self, x_amz_target: XAmzTargetGetAppsListOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetAppsListErrorBody]:
        """Returns information about the specified Firewall Manager applications list.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetAppsList"),
            headers=[
                param[XAmzTargetGetAppsListOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_apps_list_error_mapper,
            request_options=request_options,
        )

    def list_apps_lists(
        self, x_amz_target: XAmzTargetListAppsListsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListAppsListsErrorBody]:
        """Returns an array of AppsListDataSummary objects.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListAppsLists"),
            headers=[
                param[XAmzTargetListAppsListsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_apps_lists_error_mapper,
            request_options=request_options,
        )

    def put_apps_list(
        self, x_amz_target: XAmzTargetPutAppsListOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, PutAppsListErrorBody]:
        """Creates an Firewall Manager applications list.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#PutAppsList"),
            headers=[
                param[XAmzTargetPutAppsListOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=put_apps_list_error_mapper,
            request_options=request_options,
        )


class AsyncAppsListWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def delete_apps_list(
        self,
        x_amz_target: XAmzTargetFirewallManagementServiceAppsListApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteAppsListErrorBody]:
        """Permanently deletes an Firewall Manager applications list.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteAppsList"),
            headers=[
                param[XAmzTargetFirewallManagementServiceAppsListApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_apps_list_error_mapper,
            request_options=request_options,
        )

    async def get_apps_list(
        self, x_amz_target: XAmzTargetGetAppsListOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetAppsListErrorBody]:
        """Returns information about the specified Firewall Manager applications list.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetAppsList"),
            headers=[
                param[XAmzTargetGetAppsListOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_apps_list_error_mapper,
            request_options=request_options,
        )

    async def list_apps_lists(
        self, x_amz_target: XAmzTargetListAppsListsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListAppsListsErrorBody]:
        """Returns an array of AppsListDataSummary objects.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListAppsLists"),
            headers=[
                param[XAmzTargetListAppsListsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_apps_lists_error_mapper,
            request_options=request_options,
        )

    async def put_apps_list(
        self, x_amz_target: XAmzTargetPutAppsListOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, PutAppsListErrorBody]:
        """Creates an Firewall Manager applications list.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#PutAppsList"),
            headers=[
                param[XAmzTargetPutAppsListOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=put_apps_list_error_mapper,
            request_options=request_options,
        )
