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
from ..errors.get_compliance_detail_error import GetComplianceDetailErrorBody, get_compliance_detail_error_mapper
from ..models.enums.x_amz_target_firewall_management_service_compliance_api import (
    XAmzTargetFirewallManagementServiceComplianceApiOrStr,
)
from ..server.server import Server


class Compliance:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ComplianceWithRawResponse(client, server, auth)

    def get_compliance_detail(
        self,
        x_amz_target: XAmzTargetFirewallManagementServiceComplianceApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns detailed compliance information about the specified member account. Details include resources that
        are in and out of compliance with the specified policy. The reasons for resources being considered compliant
        depend on the Firewall Manager policy type.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalErrorException; InvalidInputException; InvalidOperationException;
                ResourceNotFoundException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_compliance_detail(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> ComplianceWithRawResponse:
        return self._with_raw_response


class AsyncCompliance:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncComplianceWithRawResponse(client, server, auth)

    async def get_compliance_detail(
        self,
        x_amz_target: XAmzTargetFirewallManagementServiceComplianceApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns detailed compliance information about the specified member account. Details include resources that
        are in and out of compliance with the specified policy. The reasons for resources being considered compliant
        depend on the Firewall Manager policy type.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalErrorException; InvalidInputException; InvalidOperationException;
                ResourceNotFoundException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.get_compliance_detail(x_amz_target, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncComplianceWithRawResponse:
        return self._with_raw_response


class ComplianceWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_compliance_detail(
        self,
        x_amz_target: XAmzTargetFirewallManagementServiceComplianceApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetComplianceDetailErrorBody]:
        """Returns detailed compliance information about the specified member account. Details include resources that
        are in and out of compliance with the specified policy. The reasons for resources being considered compliant
        depend on the Firewall Manager policy type.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetComplianceDetail"),
            headers=[
                param[XAmzTargetFirewallManagementServiceComplianceApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_compliance_detail_error_mapper,
            request_options=request_options,
        )


class AsyncComplianceWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def get_compliance_detail(
        self,
        x_amz_target: XAmzTargetFirewallManagementServiceComplianceApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetComplianceDetailErrorBody]:
        """Returns detailed compliance information about the specified member account. Details include resources that
        are in and out of compliance with the specified policy. The reasons for resources being considered compliant
        depend on the Firewall Manager policy type.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetComplianceDetail"),
            headers=[
                param[XAmzTargetFirewallManagementServiceComplianceApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_compliance_detail_error_mapper,
            request_options=request_options,
        )
