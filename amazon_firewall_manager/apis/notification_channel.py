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
from ..errors.delete_notification_channel_error import (
    DeleteNotificationChannelErrorBody,
    delete_notification_channel_error_mapper,
)
from ..errors.get_notification_channel_error import (
    GetNotificationChannelErrorBody,
    get_notification_channel_error_mapper,
)
from ..errors.put_notification_channel_error import (
    PutNotificationChannelErrorBody,
    put_notification_channel_error_mapper,
)
from ..models.enums.x_amz_target_firewall_management_service_notification_channel_api import (
    XAmzTargetFirewallManagementServiceNotificationChannelApiOrStr,
)
from ..models.enums.x_amz_target_get_notification_channel import XAmzTargetGetNotificationChannelOrStr
from ..models.enums.x_amz_target_put_notification_channel import XAmzTargetPutNotificationChannelOrStr
from ..server.server import Server


class NotificationChannel:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = NotificationChannelWithRawResponse(client, server, auth)

    def delete_notification_channel(
        self,
        x_amz_target: XAmzTargetFirewallManagementServiceNotificationChannelApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes an Firewall Manager association with the IAM role and the Amazon Simple Notification Service (SNS)
        topic that is used to record Firewall Manager SNS logs.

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
            self._with_raw_response.delete_notification_channel(x_amz_target, request_options=request_options)
        )

    def get_notification_channel(
        self,
        x_amz_target: XAmzTargetGetNotificationChannelOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Information about the Amazon Simple Notification Service (SNS) topic that is used to record Firewall Manager
        SNS logs.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalErrorException; InvalidOperationException; ResourceNotFoundException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.get_notification_channel(x_amz_target, request_options=request_options))

    def put_notification_channel(
        self,
        x_amz_target: XAmzTargetPutNotificationChannelOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Designates the IAM role and Amazon Simple Notification Service (SNS) topic that Firewall Manager uses to
        record SNS logs. To perform this action outside of the console, you must first configure the SNS topic's access
        policy to allow the SnsRoleName to publish SNS logs. If the SnsRoleName provided is a role other than the
        AWSServiceRoleForFMS service-linked role, this role must have a trust relationship configured to allow the
        Firewall Manager service principal fms.amazonaws.com to assume this role. For information about configuring an
        SNS access policy, see Service roles for Firewall Manager in the Firewall Manager Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalErrorException; InvalidOperationException; ResourceNotFoundException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.put_notification_channel(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> NotificationChannelWithRawResponse:
        return self._with_raw_response


class AsyncNotificationChannel:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncNotificationChannelWithRawResponse(client, server, auth)

    async def delete_notification_channel(
        self,
        x_amz_target: XAmzTargetFirewallManagementServiceNotificationChannelApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes an Firewall Manager association with the IAM role and the Amazon Simple Notification Service (SNS)
        topic that is used to record Firewall Manager SNS logs.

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
            await self._with_raw_response.delete_notification_channel(x_amz_target, request_options=request_options)
        )

    async def get_notification_channel(
        self,
        x_amz_target: XAmzTargetGetNotificationChannelOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Information about the Amazon Simple Notification Service (SNS) topic that is used to record Firewall Manager
        SNS logs.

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
            await self._with_raw_response.get_notification_channel(x_amz_target, request_options=request_options)
        )

    async def put_notification_channel(
        self,
        x_amz_target: XAmzTargetPutNotificationChannelOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Designates the IAM role and Amazon Simple Notification Service (SNS) topic that Firewall Manager uses to
        record SNS logs. To perform this action outside of the console, you must first configure the SNS topic's access
        policy to allow the SnsRoleName to publish SNS logs. If the SnsRoleName provided is a role other than the
        AWSServiceRoleForFMS service-linked role, this role must have a trust relationship configured to allow the
        Firewall Manager service principal fms.amazonaws.com to assume this role. For information about configuring an
        SNS access policy, see Service roles for Firewall Manager in the Firewall Manager Developer Guide.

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
            await self._with_raw_response.put_notification_channel(x_amz_target, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncNotificationChannelWithRawResponse:
        return self._with_raw_response


class NotificationChannelWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def delete_notification_channel(
        self,
        x_amz_target: XAmzTargetFirewallManagementServiceNotificationChannelApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteNotificationChannelErrorBody]:
        """Deletes an Firewall Manager association with the IAM role and the Amazon Simple Notification Service (SNS)
        topic that is used to record Firewall Manager SNS logs.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteNotificationChannel"),
            headers=[
                param[XAmzTargetFirewallManagementServiceNotificationChannelApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_notification_channel_error_mapper,
            request_options=request_options,
        )

    def get_notification_channel(
        self,
        x_amz_target: XAmzTargetGetNotificationChannelOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetNotificationChannelErrorBody]:
        """Information about the Amazon Simple Notification Service (SNS) topic that is used to record Firewall Manager
        SNS logs.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetNotificationChannel"),
            headers=[
                param[XAmzTargetGetNotificationChannelOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_notification_channel_error_mapper,
            request_options=request_options,
        )

    def put_notification_channel(
        self,
        x_amz_target: XAmzTargetPutNotificationChannelOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, PutNotificationChannelErrorBody]:
        """Designates the IAM role and Amazon Simple Notification Service (SNS) topic that Firewall Manager uses to
        record SNS logs. To perform this action outside of the console, you must first configure the SNS topic's access
        policy to allow the SnsRoleName to publish SNS logs. If the SnsRoleName provided is a role other than the
        AWSServiceRoleForFMS service-linked role, this role must have a trust relationship configured to allow the
        Firewall Manager service principal fms.amazonaws.com to assume this role. For information about configuring an
        SNS access policy, see Service roles for Firewall Manager in the Firewall Manager Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#PutNotificationChannel"),
            headers=[
                param[XAmzTargetPutNotificationChannelOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=put_notification_channel_error_mapper,
            request_options=request_options,
        )


class AsyncNotificationChannelWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def delete_notification_channel(
        self,
        x_amz_target: XAmzTargetFirewallManagementServiceNotificationChannelApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteNotificationChannelErrorBody]:
        """Deletes an Firewall Manager association with the IAM role and the Amazon Simple Notification Service (SNS)
        topic that is used to record Firewall Manager SNS logs.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteNotificationChannel"),
            headers=[
                param[XAmzTargetFirewallManagementServiceNotificationChannelApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_notification_channel_error_mapper,
            request_options=request_options,
        )

    async def get_notification_channel(
        self,
        x_amz_target: XAmzTargetGetNotificationChannelOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetNotificationChannelErrorBody]:
        """Information about the Amazon Simple Notification Service (SNS) topic that is used to record Firewall Manager
        SNS logs.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetNotificationChannel"),
            headers=[
                param[XAmzTargetGetNotificationChannelOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_notification_channel_error_mapper,
            request_options=request_options,
        )

    async def put_notification_channel(
        self,
        x_amz_target: XAmzTargetPutNotificationChannelOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, PutNotificationChannelErrorBody]:
        """Designates the IAM role and Amazon Simple Notification Service (SNS) topic that Firewall Manager uses to
        record SNS logs. To perform this action outside of the console, you must first configure the SNS topic's access
        policy to allow the SnsRoleName to publish SNS logs. If the SnsRoleName provided is a role other than the
        AWSServiceRoleForFMS service-linked role, this role must have a trust relationship configured to allow the
        Firewall Manager service principal fms.amazonaws.com to assume this role. For information about configuring an
        SNS access policy, see Service roles for Firewall Manager in the Firewall Manager Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#PutNotificationChannel"),
            headers=[
                param[XAmzTargetPutNotificationChannelOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=put_notification_channel_error_mapper,
            request_options=request_options,
        )
