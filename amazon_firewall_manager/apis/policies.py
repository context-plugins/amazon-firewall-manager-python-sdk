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
from ..errors.delete_policy_error import DeletePolicyErrorBody, delete_policy_error_mapper
from ..errors.get_policy_error import GetPolicyErrorBody, get_policy_error_mapper
from ..errors.list_policies_error import ListPoliciesErrorBody, list_policies_error_mapper
from ..errors.put_policy_error import PutPolicyErrorBody, put_policy_error_mapper
from ..models.enums.x_amz_target_firewall_management_service_policies_api import (
    XAmzTargetFirewallManagementServicePoliciesApiOrStr,
)
from ..models.enums.x_amz_target_get_policy import XAmzTargetGetPolicyOrStr
from ..models.enums.x_amz_target_list_policies import XAmzTargetListPoliciesOrStr
from ..models.enums.x_amz_target_put_policy import XAmzTargetPutPolicyOrStr
from ..server.server import Server


class Policies:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = PoliciesWithRawResponse(client, server, auth)

    def delete_policy(
        self,
        x_amz_target: XAmzTargetFirewallManagementServicePoliciesApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Permanently deletes an Firewall Manager policy.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalErrorException; InvalidInputException; InvalidOperationException; LimitExceededException;
                ResourceNotFoundException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_policy(x_amz_target, request_options=request_options))

    def get_policy(
        self, x_amz_target: XAmzTargetGetPolicyOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Returns information about the specified Firewall Manager policy.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalErrorException; InvalidOperationException; InvalidTypeException; ResourceNotFoundException
                ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_policy(x_amz_target, request_options=request_options))

    def list_policies(
        self, x_amz_target: XAmzTargetListPoliciesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Returns an array of PolicySummary objects.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalErrorException; InvalidOperationException; LimitExceededException;
                ResourceNotFoundException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_policies(x_amz_target, request_options=request_options))

    def put_policy(
        self, x_amz_target: XAmzTargetPutPolicyOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Creates an Firewall Manager policy. A Firewall Manager policy is specific to the individual policy type. If
        you want to enforce multiple policy types across accounts, you can create multiple policies. You can create more
        than one policy for each type. If you add a new account to an organization that you created with Organizations,
        Firewall Manager automatically applies the policy to the resources in that account that are within scope of the
        policy. Firewall Manager provides the following types of policies: WAF policy - This policy applies WAF web ACL
        protections to specified accounts and resources. Shield Advanced policy - This policy applies Shield Advanced
        protection to specified accounts and resources. Security Groups policy - This type of policy gives you control
        over security groups that are in use throughout your organization in Organizations and lets you enforce a
        baseline set of rules across your organization. Network ACL policy - This type of policy gives you control over
        the network ACLs that are in use throughout your organization in Organizations and lets you enforce a baseline
        set of first and last network ACL rules across your organization. Network Firewall policy - T

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalErrorException; InvalidInputException; InvalidOperationException; InvalidTypeException;
                LimitExceededException; ResourceNotFoundException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.put_policy(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> PoliciesWithRawResponse:
        return self._with_raw_response


class AsyncPolicies:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncPoliciesWithRawResponse(client, server, auth)

    async def delete_policy(
        self,
        x_amz_target: XAmzTargetFirewallManagementServicePoliciesApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Permanently deletes an Firewall Manager policy.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalErrorException; InvalidInputException; InvalidOperationException; LimitExceededException;
                ResourceNotFoundException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_policy(x_amz_target, request_options=request_options))

    async def get_policy(
        self, x_amz_target: XAmzTargetGetPolicyOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Returns information about the specified Firewall Manager policy.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalErrorException; InvalidOperationException; InvalidTypeException; ResourceNotFoundException
                ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_policy(x_amz_target, request_options=request_options))

    async def list_policies(
        self, x_amz_target: XAmzTargetListPoliciesOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Returns an array of PolicySummary objects.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalErrorException; InvalidOperationException; LimitExceededException;
                ResourceNotFoundException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.list_policies(x_amz_target, request_options=request_options))

    async def put_policy(
        self, x_amz_target: XAmzTargetPutPolicyOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Creates an Firewall Manager policy. A Firewall Manager policy is specific to the individual policy type. If
        you want to enforce multiple policy types across accounts, you can create multiple policies. You can create more
        than one policy for each type. If you add a new account to an organization that you created with Organizations,
        Firewall Manager automatically applies the policy to the resources in that account that are within scope of the
        policy. Firewall Manager provides the following types of policies: WAF policy - This policy applies WAF web ACL
        protections to specified accounts and resources. Shield Advanced policy - This policy applies Shield Advanced
        protection to specified accounts and resources. Security Groups policy - This type of policy gives you control
        over security groups that are in use throughout your organization in Organizations and lets you enforce a
        baseline set of rules across your organization. Network ACL policy - This type of policy gives you control over
        the network ACLs that are in use throughout your organization in Organizations and lets you enforce a baseline
        set of first and last network ACL rules across your organization. Network Firewall policy - T

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalErrorException; InvalidInputException; InvalidOperationException; InvalidTypeException;
                LimitExceededException; ResourceNotFoundException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.put_policy(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncPoliciesWithRawResponse:
        return self._with_raw_response


class PoliciesWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def delete_policy(
        self,
        x_amz_target: XAmzTargetFirewallManagementServicePoliciesApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeletePolicyErrorBody]:
        """Permanently deletes an Firewall Manager policy.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeletePolicy"),
            headers=[
                param[XAmzTargetFirewallManagementServicePoliciesApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_policy_error_mapper,
            request_options=request_options,
        )

    def get_policy(
        self, x_amz_target: XAmzTargetGetPolicyOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetPolicyErrorBody]:
        """Returns information about the specified Firewall Manager policy.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetPolicy"),
            headers=[
                param[XAmzTargetGetPolicyOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_policy_error_mapper,
            request_options=request_options,
        )

    def list_policies(
        self, x_amz_target: XAmzTargetListPoliciesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListPoliciesErrorBody]:
        """Returns an array of PolicySummary objects.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListPolicies"),
            headers=[
                param[XAmzTargetListPoliciesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_policies_error_mapper,
            request_options=request_options,
        )

    def put_policy(
        self, x_amz_target: XAmzTargetPutPolicyOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, PutPolicyErrorBody]:
        """Creates an Firewall Manager policy. A Firewall Manager policy is specific to the individual policy type. If
        you want to enforce multiple policy types across accounts, you can create multiple policies. You can create more
        than one policy for each type. If you add a new account to an organization that you created with Organizations,
        Firewall Manager automatically applies the policy to the resources in that account that are within scope of the
        policy. Firewall Manager provides the following types of policies: WAF policy - This policy applies WAF web ACL
        protections to specified accounts and resources. Shield Advanced policy - This policy applies Shield Advanced
        protection to specified accounts and resources. Security Groups policy - This type of policy gives you control
        over security groups that are in use throughout your organization in Organizations and lets you enforce a
        baseline set of rules across your organization. Network ACL policy - This type of policy gives you control over
        the network ACLs that are in use throughout your organization in Organizations and lets you enforce a baseline
        set of first and last network ACL rules across your organization. Network Firewall policy - T

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#PutPolicy"),
            headers=[
                param[XAmzTargetPutPolicyOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=put_policy_error_mapper,
            request_options=request_options,
        )


class AsyncPoliciesWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def delete_policy(
        self,
        x_amz_target: XAmzTargetFirewallManagementServicePoliciesApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeletePolicyErrorBody]:
        """Permanently deletes an Firewall Manager policy.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeletePolicy"),
            headers=[
                param[XAmzTargetFirewallManagementServicePoliciesApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_policy_error_mapper,
            request_options=request_options,
        )

    async def get_policy(
        self, x_amz_target: XAmzTargetGetPolicyOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetPolicyErrorBody]:
        """Returns information about the specified Firewall Manager policy.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetPolicy"),
            headers=[
                param[XAmzTargetGetPolicyOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_policy_error_mapper,
            request_options=request_options,
        )

    async def list_policies(
        self, x_amz_target: XAmzTargetListPoliciesOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListPoliciesErrorBody]:
        """Returns an array of PolicySummary objects.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListPolicies"),
            headers=[
                param[XAmzTargetListPoliciesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_policies_error_mapper,
            request_options=request_options,
        )

    async def put_policy(
        self, x_amz_target: XAmzTargetPutPolicyOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, PutPolicyErrorBody]:
        """Creates an Firewall Manager policy. A Firewall Manager policy is specific to the individual policy type. If
        you want to enforce multiple policy types across accounts, you can create multiple policies. You can create more
        than one policy for each type. If you add a new account to an organization that you created with Organizations,
        Firewall Manager automatically applies the policy to the resources in that account that are within scope of the
        policy. Firewall Manager provides the following types of policies: WAF policy - This policy applies WAF web ACL
        protections to specified accounts and resources. Shield Advanced policy - This policy applies Shield Advanced
        protection to specified accounts and resources. Security Groups policy - This type of policy gives you control
        over security groups that are in use throughout your organization in Organizations and lets you enforce a
        baseline set of rules across your organization. Network ACL policy - This type of policy gives you control over
        the network ACLs that are in use throughout your organization in Organizations and lets you enforce a baseline
        set of first and last network ACL rules across your organization. Network Firewall policy - T

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#PutPolicy"),
            headers=[
                param[XAmzTargetPutPolicyOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=put_policy_error_mapper,
            request_options=request_options,
        )
