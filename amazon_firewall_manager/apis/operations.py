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
from ..errors.associate_third_party_firewall_error import (
    AssociateThirdPartyFirewallErrorBody,
    associate_third_party_firewall_error_mapper,
)
from ..errors.delete_resource_set_error import DeleteResourceSetErrorBody, delete_resource_set_error_mapper
from ..errors.disassociate_third_party_firewall_error import (
    DisassociateThirdPartyFirewallErrorBody,
    disassociate_third_party_firewall_error_mapper,
)
from ..errors.get_admin_scope_error import GetAdminScopeErrorBody, get_admin_scope_error_mapper
from ..errors.get_protection_status_error import GetProtectionStatusErrorBody, get_protection_status_error_mapper
from ..errors.get_resource_set_error import GetResourceSetErrorBody, get_resource_set_error_mapper
from ..errors.get_third_party_firewall_association_status_error import (
    GetThirdPartyFirewallAssociationStatusErrorBody,
    get_third_party_firewall_association_status_error_mapper,
)
from ..errors.get_violation_details_error import GetViolationDetailsErrorBody, get_violation_details_error_mapper
from ..errors.list_admins_managing_account_error import (
    ListAdminsManagingAccountErrorBody,
    list_admins_managing_account_error_mapper,
)
from ..errors.list_compliance_status_error import ListComplianceStatusErrorBody, list_compliance_status_error_mapper
from ..errors.list_discovered_resources_error import (
    ListDiscoveredResourcesErrorBody,
    list_discovered_resources_error_mapper,
)
from ..errors.list_resource_set_resources_error import (
    ListResourceSetResourcesErrorBody,
    list_resource_set_resources_error_mapper,
)
from ..errors.list_third_party_firewall_firewall_policies_error import (
    ListThirdPartyFirewallFirewallPoliciesErrorBody,
    list_third_party_firewall_firewall_policies_error_mapper,
)
from ..models.enums.x_amz_target_delete_resource_set import XAmzTargetDeleteResourceSetOrStr
from ..models.enums.x_amz_target_disassociate_third_party_firewall import XAmzTargetDisassociateThirdPartyFirewallOrStr
from ..models.enums.x_amz_target_firewall_management_service_operations_api import (
    XAmzTargetFirewallManagementServiceOperationsApiOrStr,
)
from ..models.enums.x_amz_target_get_admin_scope import XAmzTargetGetAdminScopeOrStr
from ..models.enums.x_amz_target_get_protection_status import XAmzTargetGetProtectionStatusOrStr
from ..models.enums.x_amz_target_get_resource_set import XAmzTargetGetResourceSetOrStr
from ..models.enums.x_amz_target_get_third_party_firewall_association_status import (
    XAmzTargetGetThirdPartyFirewallAssociationStatusOrStr,
)
from ..models.enums.x_amz_target_get_violation_details import XAmzTargetGetViolationDetailsOrStr
from ..models.enums.x_amz_target_list_admins_managing_account import XAmzTargetListAdminsManagingAccountOrStr
from ..models.enums.x_amz_target_list_compliance_status import XAmzTargetListComplianceStatusOrStr
from ..models.enums.x_amz_target_list_discovered_resources import XAmzTargetListDiscoveredResourcesOrStr
from ..models.enums.x_amz_target_list_resource_set_resources import XAmzTargetListResourceSetResourcesOrStr
from ..models.enums.x_amz_target_list_third_party_firewall_firewall_policies import (
    XAmzTargetListThirdPartyFirewallFirewallPoliciesOrStr,
)
from ..server.server import Server


class Operations:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = OperationsWithRawResponse(client, server, auth)

    def associate_third_party_firewall(
        self,
        x_amz_target: XAmzTargetFirewallManagementServiceOperationsApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Sets the Firewall Manager policy administrator as a tenant administrator of a third-party firewall service. A
        tenant is an instance of the third-party firewall service that's associated with your Amazon Web Services
        customer account.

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
            self._with_raw_response.associate_third_party_firewall(x_amz_target, request_options=request_options)
        )

    def delete_resource_set(
        self, x_amz_target: XAmzTargetDeleteResourceSetOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Deletes the specified ResourceSet.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalErrorException; InvalidInputException; InvalidOperationException;
                ResourceNotFoundException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_resource_set(x_amz_target, request_options=request_options))

    def disassociate_third_party_firewall(
        self,
        x_amz_target: XAmzTargetDisassociateThirdPartyFirewallOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Disassociates a Firewall Manager policy administrator from a third-party firewall tenant. When you call
        DisassociateThirdPartyFirewall, the third-party firewall vendor deletes all of the firewalls that are associated
        with the account.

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
            self._with_raw_response.disassociate_third_party_firewall(x_amz_target, request_options=request_options)
        )

    def get_admin_scope(
        self, x_amz_target: XAmzTargetGetAdminScopeOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Returns information about the specified account's administrative scope. The administrative scope defines the
        resources that an Firewall Manager administrator can manage.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalErrorException; InvalidInputException; InvalidOperationException; LimitExceededException;
                ResourceNotFoundException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_admin_scope(x_amz_target, request_options=request_options))

    def get_protection_status(
        self, x_amz_target: XAmzTargetGetProtectionStatusOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """If you created a Shield Advanced policy, returns policy-level attack summary information in the event of a
        potential DDoS attack. Other policy types are currently unsupported.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalErrorException; InvalidInputException; ResourceNotFoundException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.get_protection_status(x_amz_target, request_options=request_options))

    def get_resource_set(
        self, x_amz_target: XAmzTargetGetResourceSetOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Gets information about a specific resource set.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalErrorException; InvalidInputException; InvalidOperationException;
                ResourceNotFoundException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_resource_set(x_amz_target, request_options=request_options))

    def get_third_party_firewall_association_status(
        self,
        x_amz_target: XAmzTargetGetThirdPartyFirewallAssociationStatusOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """The onboarding status of a Firewall Manager admin account to third-party firewall vendor tenant.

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
            self._with_raw_response.get_third_party_firewall_association_status(
                x_amz_target, request_options=request_options
            ),
        )

    def get_violation_details(
        self, x_amz_target: XAmzTargetGetViolationDetailsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Retrieves violations for a resource based on the specified Firewall Manager policy and Amazon Web Services
        account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalErrorException; InvalidInputException; ResourceNotFoundException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.get_violation_details(x_amz_target, request_options=request_options))

    def list_admins_managing_account(
        self,
        x_amz_target: XAmzTargetListAdminsManagingAccountOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Lists the accounts that are managing the specified Organizations member account. This is useful for any
        member account so that they can view the accounts who are managing their account. This operation only returns
        the managing administrators that have the requested account within their AdminScope.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalErrorException; InvalidInputException; ResourceNotFoundException ``error`` is
                ``RawError``."""
        return unwrap(
            self._with_raw_response.list_admins_managing_account(x_amz_target, request_options=request_options)
        )

    def list_compliance_status(
        self, x_amz_target: XAmzTargetListComplianceStatusOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Returns an array of PolicyComplianceStatus objects. Use PolicyComplianceStatus to get a summary of which
        member accounts are protected by the specified policy.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalErrorException; ResourceNotFoundException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_compliance_status(x_amz_target, request_options=request_options))

    def list_discovered_resources(
        self,
        x_amz_target: XAmzTargetListDiscoveredResourcesOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns an array of resources in the organization's accounts that are available to be associated with a
        resource set.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalErrorException; InvalidInputException; InvalidOperationException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.list_discovered_resources(x_amz_target, request_options=request_options))

    def list_resource_set_resources(
        self,
        x_amz_target: XAmzTargetListResourceSetResourcesOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns an array of resources that are currently associated to a resource set.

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
            self._with_raw_response.list_resource_set_resources(x_amz_target, request_options=request_options)
        )

    def list_third_party_firewall_firewall_policies(
        self,
        x_amz_target: XAmzTargetListThirdPartyFirewallFirewallPoliciesOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves a list of all of the third-party firewall policies that are associated with the third-party
        firewall administrator's account.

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
            self._with_raw_response.list_third_party_firewall_firewall_policies(
                x_amz_target, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> OperationsWithRawResponse:
        return self._with_raw_response


class AsyncOperations:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncOperationsWithRawResponse(client, server, auth)

    async def associate_third_party_firewall(
        self,
        x_amz_target: XAmzTargetFirewallManagementServiceOperationsApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Sets the Firewall Manager policy administrator as a tenant administrator of a third-party firewall service. A
        tenant is an instance of the third-party firewall service that's associated with your Amazon Web Services
        customer account.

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
            await self._with_raw_response.associate_third_party_firewall(x_amz_target, request_options=request_options)
        )

    async def delete_resource_set(
        self,
        x_amz_target: XAmzTargetDeleteResourceSetOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the specified ResourceSet.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalErrorException; InvalidInputException; InvalidOperationException;
                ResourceNotFoundException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_resource_set(x_amz_target, request_options=request_options))

    async def disassociate_third_party_firewall(
        self,
        x_amz_target: XAmzTargetDisassociateThirdPartyFirewallOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Disassociates a Firewall Manager policy administrator from a third-party firewall tenant. When you call
        DisassociateThirdPartyFirewall, the third-party firewall vendor deletes all of the firewalls that are associated
        with the account.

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
            await self._with_raw_response.disassociate_third_party_firewall(
                x_amz_target, request_options=request_options
            ),
        )

    async def get_admin_scope(
        self, x_amz_target: XAmzTargetGetAdminScopeOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Returns information about the specified account's administrative scope. The administrative scope defines the
        resources that an Firewall Manager administrator can manage.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalErrorException; InvalidInputException; InvalidOperationException; LimitExceededException;
                ResourceNotFoundException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_admin_scope(x_amz_target, request_options=request_options))

    async def get_protection_status(
        self,
        x_amz_target: XAmzTargetGetProtectionStatusOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """If you created a Shield Advanced policy, returns policy-level attack summary information in the event of a
        potential DDoS attack. Other policy types are currently unsupported.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalErrorException; InvalidInputException; ResourceNotFoundException ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.get_protection_status(x_amz_target, request_options=request_options)
        )

    async def get_resource_set(
        self, x_amz_target: XAmzTargetGetResourceSetOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Gets information about a specific resource set.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalErrorException; InvalidInputException; InvalidOperationException;
                ResourceNotFoundException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_resource_set(x_amz_target, request_options=request_options))

    async def get_third_party_firewall_association_status(
        self,
        x_amz_target: XAmzTargetGetThirdPartyFirewallAssociationStatusOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """The onboarding status of a Firewall Manager admin account to third-party firewall vendor tenant.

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
            await self._with_raw_response.get_third_party_firewall_association_status(
                x_amz_target, request_options=request_options
            ),
        )

    async def get_violation_details(
        self,
        x_amz_target: XAmzTargetGetViolationDetailsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves violations for a resource based on the specified Firewall Manager policy and Amazon Web Services
        account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalErrorException; InvalidInputException; ResourceNotFoundException ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.get_violation_details(x_amz_target, request_options=request_options)
        )

    async def list_admins_managing_account(
        self,
        x_amz_target: XAmzTargetListAdminsManagingAccountOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Lists the accounts that are managing the specified Organizations member account. This is useful for any
        member account so that they can view the accounts who are managing their account. This operation only returns
        the managing administrators that have the requested account within their AdminScope.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalErrorException; InvalidInputException; ResourceNotFoundException ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.list_admins_managing_account(x_amz_target, request_options=request_options)
        )

    async def list_compliance_status(
        self,
        x_amz_target: XAmzTargetListComplianceStatusOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns an array of PolicyComplianceStatus objects. Use PolicyComplianceStatus to get a summary of which
        member accounts are protected by the specified policy.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalErrorException; ResourceNotFoundException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.list_compliance_status(x_amz_target, request_options=request_options)
        )

    async def list_discovered_resources(
        self,
        x_amz_target: XAmzTargetListDiscoveredResourcesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns an array of resources in the organization's accounts that are available to be associated with a
        resource set.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalErrorException; InvalidInputException; InvalidOperationException ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.list_discovered_resources(x_amz_target, request_options=request_options)
        )

    async def list_resource_set_resources(
        self,
        x_amz_target: XAmzTargetListResourceSetResourcesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns an array of resources that are currently associated to a resource set.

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
            await self._with_raw_response.list_resource_set_resources(x_amz_target, request_options=request_options)
        )

    async def list_third_party_firewall_firewall_policies(
        self,
        x_amz_target: XAmzTargetListThirdPartyFirewallFirewallPoliciesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves a list of all of the third-party firewall policies that are associated with the third-party
        firewall administrator's account.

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
            await self._with_raw_response.list_third_party_firewall_firewall_policies(
                x_amz_target, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncOperationsWithRawResponse:
        return self._with_raw_response


class OperationsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def associate_third_party_firewall(
        self,
        x_amz_target: XAmzTargetFirewallManagementServiceOperationsApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, AssociateThirdPartyFirewallErrorBody]:
        """Sets the Firewall Manager policy administrator as a tenant administrator of a third-party firewall service. A
        tenant is an instance of the third-party firewall service that's associated with your Amazon Web Services
        customer account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#AssociateThirdPartyFirewall"),
            headers=[
                param[XAmzTargetFirewallManagementServiceOperationsApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=associate_third_party_firewall_error_mapper,
            request_options=request_options,
        )

    def delete_resource_set(
        self, x_amz_target: XAmzTargetDeleteResourceSetOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteResourceSetErrorBody]:
        """Deletes the specified ResourceSet.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteResourceSet"),
            headers=[
                param[XAmzTargetDeleteResourceSetOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_resource_set_error_mapper,
            request_options=request_options,
        )

    def disassociate_third_party_firewall(
        self,
        x_amz_target: XAmzTargetDisassociateThirdPartyFirewallOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DisassociateThirdPartyFirewallErrorBody]:
        """Disassociates a Firewall Manager policy administrator from a third-party firewall tenant. When you call
        DisassociateThirdPartyFirewall, the third-party firewall vendor deletes all of the firewalls that are associated
        with the account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DisassociateThirdPartyFirewall"),
            headers=[
                param[XAmzTargetDisassociateThirdPartyFirewallOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=disassociate_third_party_firewall_error_mapper,
            request_options=request_options,
        )

    def get_admin_scope(
        self, x_amz_target: XAmzTargetGetAdminScopeOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetAdminScopeErrorBody]:
        """Returns information about the specified account's administrative scope. The administrative scope defines the
        resources that an Firewall Manager administrator can manage.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetAdminScope"),
            headers=[
                param[XAmzTargetGetAdminScopeOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_admin_scope_error_mapper,
            request_options=request_options,
        )

    def get_protection_status(
        self, x_amz_target: XAmzTargetGetProtectionStatusOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetProtectionStatusErrorBody]:
        """If you created a Shield Advanced policy, returns policy-level attack summary information in the event of a
        potential DDoS attack. Other policy types are currently unsupported.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetProtectionStatus"),
            headers=[
                param[XAmzTargetGetProtectionStatusOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_protection_status_error_mapper,
            request_options=request_options,
        )

    def get_resource_set(
        self, x_amz_target: XAmzTargetGetResourceSetOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetResourceSetErrorBody]:
        """Gets information about a specific resource set.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetResourceSet"),
            headers=[
                param[XAmzTargetGetResourceSetOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_resource_set_error_mapper,
            request_options=request_options,
        )

    def get_third_party_firewall_association_status(
        self,
        x_amz_target: XAmzTargetGetThirdPartyFirewallAssociationStatusOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetThirdPartyFirewallAssociationStatusErrorBody]:
        """The onboarding status of a Firewall Manager admin account to third-party firewall vendor tenant.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetThirdPartyFirewallAssociationStatus"),
            headers=[
                param[XAmzTargetGetThirdPartyFirewallAssociationStatusOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_third_party_firewall_association_status_error_mapper,
            request_options=request_options,
        )

    def get_violation_details(
        self, x_amz_target: XAmzTargetGetViolationDetailsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetViolationDetailsErrorBody]:
        """Retrieves violations for a resource based on the specified Firewall Manager policy and Amazon Web Services
        account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetViolationDetails"),
            headers=[
                param[XAmzTargetGetViolationDetailsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_violation_details_error_mapper,
            request_options=request_options,
        )

    def list_admins_managing_account(
        self,
        x_amz_target: XAmzTargetListAdminsManagingAccountOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListAdminsManagingAccountErrorBody]:
        """Lists the accounts that are managing the specified Organizations member account. This is useful for any
        member account so that they can view the accounts who are managing their account. This operation only returns
        the managing administrators that have the requested account within their AdminScope.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListAdminsManagingAccount"),
            headers=[
                param[XAmzTargetListAdminsManagingAccountOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_admins_managing_account_error_mapper,
            request_options=request_options,
        )

    def list_compliance_status(
        self, x_amz_target: XAmzTargetListComplianceStatusOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListComplianceStatusErrorBody]:
        """Returns an array of PolicyComplianceStatus objects. Use PolicyComplianceStatus to get a summary of which
        member accounts are protected by the specified policy.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListComplianceStatus"),
            headers=[
                param[XAmzTargetListComplianceStatusOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_compliance_status_error_mapper,
            request_options=request_options,
        )

    def list_discovered_resources(
        self,
        x_amz_target: XAmzTargetListDiscoveredResourcesOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListDiscoveredResourcesErrorBody]:
        """Returns an array of resources in the organization's accounts that are available to be associated with a
        resource set.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListDiscoveredResources"),
            headers=[
                param[XAmzTargetListDiscoveredResourcesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_discovered_resources_error_mapper,
            request_options=request_options,
        )

    def list_resource_set_resources(
        self,
        x_amz_target: XAmzTargetListResourceSetResourcesOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListResourceSetResourcesErrorBody]:
        """Returns an array of resources that are currently associated to a resource set.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListResourceSetResources"),
            headers=[
                param[XAmzTargetListResourceSetResourcesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_resource_set_resources_error_mapper,
            request_options=request_options,
        )

    def list_third_party_firewall_firewall_policies(
        self,
        x_amz_target: XAmzTargetListThirdPartyFirewallFirewallPoliciesOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListThirdPartyFirewallFirewallPoliciesErrorBody]:
        """Retrieves a list of all of the third-party firewall policies that are associated with the third-party
        firewall administrator's account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListThirdPartyFirewallFirewallPolicies"),
            headers=[
                param[XAmzTargetListThirdPartyFirewallFirewallPoliciesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_third_party_firewall_firewall_policies_error_mapper,
            request_options=request_options,
        )


class AsyncOperationsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def associate_third_party_firewall(
        self,
        x_amz_target: XAmzTargetFirewallManagementServiceOperationsApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, AssociateThirdPartyFirewallErrorBody]:
        """Sets the Firewall Manager policy administrator as a tenant administrator of a third-party firewall service. A
        tenant is an instance of the third-party firewall service that's associated with your Amazon Web Services
        customer account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#AssociateThirdPartyFirewall"),
            headers=[
                param[XAmzTargetFirewallManagementServiceOperationsApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=associate_third_party_firewall_error_mapper,
            request_options=request_options,
        )

    async def delete_resource_set(
        self,
        x_amz_target: XAmzTargetDeleteResourceSetOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteResourceSetErrorBody]:
        """Deletes the specified ResourceSet.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteResourceSet"),
            headers=[
                param[XAmzTargetDeleteResourceSetOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_resource_set_error_mapper,
            request_options=request_options,
        )

    async def disassociate_third_party_firewall(
        self,
        x_amz_target: XAmzTargetDisassociateThirdPartyFirewallOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DisassociateThirdPartyFirewallErrorBody]:
        """Disassociates a Firewall Manager policy administrator from a third-party firewall tenant. When you call
        DisassociateThirdPartyFirewall, the third-party firewall vendor deletes all of the firewalls that are associated
        with the account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DisassociateThirdPartyFirewall"),
            headers=[
                param[XAmzTargetDisassociateThirdPartyFirewallOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=disassociate_third_party_firewall_error_mapper,
            request_options=request_options,
        )

    async def get_admin_scope(
        self, x_amz_target: XAmzTargetGetAdminScopeOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetAdminScopeErrorBody]:
        """Returns information about the specified account's administrative scope. The administrative scope defines the
        resources that an Firewall Manager administrator can manage.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetAdminScope"),
            headers=[
                param[XAmzTargetGetAdminScopeOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_admin_scope_error_mapper,
            request_options=request_options,
        )

    async def get_protection_status(
        self,
        x_amz_target: XAmzTargetGetProtectionStatusOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetProtectionStatusErrorBody]:
        """If you created a Shield Advanced policy, returns policy-level attack summary information in the event of a
        potential DDoS attack. Other policy types are currently unsupported.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetProtectionStatus"),
            headers=[
                param[XAmzTargetGetProtectionStatusOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_protection_status_error_mapper,
            request_options=request_options,
        )

    async def get_resource_set(
        self, x_amz_target: XAmzTargetGetResourceSetOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetResourceSetErrorBody]:
        """Gets information about a specific resource set.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetResourceSet"),
            headers=[
                param[XAmzTargetGetResourceSetOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_resource_set_error_mapper,
            request_options=request_options,
        )

    async def get_third_party_firewall_association_status(
        self,
        x_amz_target: XAmzTargetGetThirdPartyFirewallAssociationStatusOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetThirdPartyFirewallAssociationStatusErrorBody]:
        """The onboarding status of a Firewall Manager admin account to third-party firewall vendor tenant.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetThirdPartyFirewallAssociationStatus"),
            headers=[
                param[XAmzTargetGetThirdPartyFirewallAssociationStatusOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_third_party_firewall_association_status_error_mapper,
            request_options=request_options,
        )

    async def get_violation_details(
        self,
        x_amz_target: XAmzTargetGetViolationDetailsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetViolationDetailsErrorBody]:
        """Retrieves violations for a resource based on the specified Firewall Manager policy and Amazon Web Services
        account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetViolationDetails"),
            headers=[
                param[XAmzTargetGetViolationDetailsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_violation_details_error_mapper,
            request_options=request_options,
        )

    async def list_admins_managing_account(
        self,
        x_amz_target: XAmzTargetListAdminsManagingAccountOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListAdminsManagingAccountErrorBody]:
        """Lists the accounts that are managing the specified Organizations member account. This is useful for any
        member account so that they can view the accounts who are managing their account. This operation only returns
        the managing administrators that have the requested account within their AdminScope.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListAdminsManagingAccount"),
            headers=[
                param[XAmzTargetListAdminsManagingAccountOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_admins_managing_account_error_mapper,
            request_options=request_options,
        )

    async def list_compliance_status(
        self,
        x_amz_target: XAmzTargetListComplianceStatusOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListComplianceStatusErrorBody]:
        """Returns an array of PolicyComplianceStatus objects. Use PolicyComplianceStatus to get a summary of which
        member accounts are protected by the specified policy.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListComplianceStatus"),
            headers=[
                param[XAmzTargetListComplianceStatusOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_compliance_status_error_mapper,
            request_options=request_options,
        )

    async def list_discovered_resources(
        self,
        x_amz_target: XAmzTargetListDiscoveredResourcesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListDiscoveredResourcesErrorBody]:
        """Returns an array of resources in the organization's accounts that are available to be associated with a
        resource set.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListDiscoveredResources"),
            headers=[
                param[XAmzTargetListDiscoveredResourcesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_discovered_resources_error_mapper,
            request_options=request_options,
        )

    async def list_resource_set_resources(
        self,
        x_amz_target: XAmzTargetListResourceSetResourcesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListResourceSetResourcesErrorBody]:
        """Returns an array of resources that are currently associated to a resource set.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListResourceSetResources"),
            headers=[
                param[XAmzTargetListResourceSetResourcesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_resource_set_resources_error_mapper,
            request_options=request_options,
        )

    async def list_third_party_firewall_firewall_policies(
        self,
        x_amz_target: XAmzTargetListThirdPartyFirewallFirewallPoliciesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListThirdPartyFirewallFirewallPoliciesErrorBody]:
        """Retrieves a list of all of the third-party firewall policies that are associated with the third-party
        firewall administrator's account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListThirdPartyFirewallFirewallPolicies"),
            headers=[
                param[XAmzTargetListThirdPartyFirewallFirewallPoliciesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_third_party_firewall_firewall_policies_error_mapper,
            request_options=request_options,
        )
