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
from ..errors.associate_admin_account_error import AssociateAdminAccountErrorBody, associate_admin_account_error_mapper
from ..errors.disassociate_admin_account_error import (
    DisassociateAdminAccountErrorBody,
    disassociate_admin_account_error_mapper,
)
from ..errors.get_admin_account_error import GetAdminAccountErrorBody, get_admin_account_error_mapper
from ..errors.list_admin_accounts_for_organization_error import (
    ListAdminAccountsForOrganizationErrorBody,
    list_admin_accounts_for_organization_error_mapper,
)
from ..errors.put_admin_account_error import PutAdminAccountErrorBody, put_admin_account_error_mapper
from ..models.enums.x_amz_target import XAmzTargetOrStr
from ..models.enums.x_amz_target_disassociate_admin_account import XAmzTargetDisassociateAdminAccountOrStr
from ..models.enums.x_amz_target_get_admin_account import XAmzTargetGetAdminAccountOrStr
from ..models.enums.x_amz_target_list_admin_accounts_for_organization import (
    XAmzTargetListAdminAccountsForOrganizationOrStr,
)
from ..models.enums.x_amz_target_put_admin_account import XAmzTargetPutAdminAccountOrStr
from ..server.server import Server


class AdminAccounts:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = AdminAccountsWithRawResponse(client, server, auth)

    def associate_admin_account(
        self, x_amz_target: XAmzTargetOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Sets a Firewall Manager default administrator account. The Firewall Manager default administrator account can
        manage third-party firewalls and has full administrative scope that allows administration of all policy types,
        accounts, organizational units, and Regions. This account must be a member account of the organization in
        Organizations whose resources you want to protect. For information about working with Firewall Manager
        administrator accounts, see Managing Firewall Manager administrators in the Firewall Manager Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalErrorException; InvalidInputException; InvalidOperationException; LimitExceededException;
                ResourceNotFoundException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.associate_admin_account(x_amz_target, request_options=request_options))

    def disassociate_admin_account(
        self,
        x_amz_target: XAmzTargetDisassociateAdminAccountOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Disassociates an Firewall Manager administrator account. To set a different account as an Firewall Manager
        administrator, submit a PutAdminAccount request. To set an account as a default administrator account, you must
        submit an AssociateAdminAccount request. Disassociation of the default administrator account follows the first
        in, last out principle. If you are the default administrator, all Firewall Manager administrators within the
        organization must first disassociate their accounts before you can disassociate your account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalErrorException; InvalidOperationException; ResourceNotFoundException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.disassociate_admin_account(x_amz_target, request_options=request_options))

    def get_admin_account(
        self, x_amz_target: XAmzTargetGetAdminAccountOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Returns the Organizations account that is associated with Firewall Manager as the Firewall Manager default
        administrator.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalErrorException; InvalidOperationException; ResourceNotFoundException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.get_admin_account(x_amz_target, request_options=request_options))

    def list_admin_accounts_for_organization(
        self,
        x_amz_target: XAmzTargetListAdminAccountsForOrganizationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns a AdminAccounts object that lists the Firewall Manager administrators within the organization that
        are onboarded to Firewall Manager by AssociateAdminAccount. This operation can be called only from the
        organization's management account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalErrorException; InvalidOperationException; LimitExceededException;
                ResourceNotFoundException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.list_admin_accounts_for_organization(x_amz_target, request_options=request_options)
        )

    def put_admin_account(
        self, x_amz_target: XAmzTargetPutAdminAccountOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Creates or updates an Firewall Manager administrator account. The account must be a member of the
        organization that was onboarded to Firewall Manager by AssociateAdminAccount. Only the organization's management
        account can create an Firewall Manager administrator account. When you create an Firewall Manager administrator
        account, the service checks to see if the account is already a delegated administrator within Organizations. If
        the account isn't a delegated administrator, Firewall Manager calls Organizations to delegate the account within
        Organizations. For more information about administrator accounts within Organizations, see Managing the Amazon
        Web Services Accounts in Your Organization.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalErrorException; InvalidInputException; InvalidOperationException; LimitExceededException
                ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.put_admin_account(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AdminAccountsWithRawResponse:
        return self._with_raw_response


class AsyncAdminAccounts:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncAdminAccountsWithRawResponse(client, server, auth)

    async def associate_admin_account(
        self, x_amz_target: XAmzTargetOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Sets a Firewall Manager default administrator account. The Firewall Manager default administrator account can
        manage third-party firewalls and has full administrative scope that allows administration of all policy types,
        accounts, organizational units, and Regions. This account must be a member account of the organization in
        Organizations whose resources you want to protect. For information about working with Firewall Manager
        administrator accounts, see Managing Firewall Manager administrators in the Firewall Manager Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalErrorException; InvalidInputException; InvalidOperationException; LimitExceededException;
                ResourceNotFoundException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.associate_admin_account(x_amz_target, request_options=request_options)
        )

    async def disassociate_admin_account(
        self,
        x_amz_target: XAmzTargetDisassociateAdminAccountOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Disassociates an Firewall Manager administrator account. To set a different account as an Firewall Manager
        administrator, submit a PutAdminAccount request. To set an account as a default administrator account, you must
        submit an AssociateAdminAccount request. Disassociation of the default administrator account follows the first
        in, last out principle. If you are the default administrator, all Firewall Manager administrators within the
        organization must first disassociate their accounts before you can disassociate your account.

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
            await self._with_raw_response.disassociate_admin_account(x_amz_target, request_options=request_options)
        )

    async def get_admin_account(
        self, x_amz_target: XAmzTargetGetAdminAccountOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Returns the Organizations account that is associated with Firewall Manager as the Firewall Manager default
        administrator.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalErrorException; InvalidOperationException; ResourceNotFoundException ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.get_admin_account(x_amz_target, request_options=request_options))

    async def list_admin_accounts_for_organization(
        self,
        x_amz_target: XAmzTargetListAdminAccountsForOrganizationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns a AdminAccounts object that lists the Firewall Manager administrators within the organization that
        are onboarded to Firewall Manager by AssociateAdminAccount. This operation can be called only from the
        organization's management account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalErrorException; InvalidOperationException; LimitExceededException;
                ResourceNotFoundException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.list_admin_accounts_for_organization(
                x_amz_target, request_options=request_options
            ),
        )

    async def put_admin_account(
        self, x_amz_target: XAmzTargetPutAdminAccountOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Creates or updates an Firewall Manager administrator account. The account must be a member of the
        organization that was onboarded to Firewall Manager by AssociateAdminAccount. Only the organization's management
        account can create an Firewall Manager administrator account. When you create an Firewall Manager administrator
        account, the service checks to see if the account is already a delegated administrator within Organizations. If
        the account isn't a delegated administrator, Firewall Manager calls Organizations to delegate the account within
        Organizations. For more information about administrator accounts within Organizations, see Managing the Amazon
        Web Services Accounts in Your Organization.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalErrorException; InvalidInputException; InvalidOperationException; LimitExceededException
                ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.put_admin_account(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncAdminAccountsWithRawResponse:
        return self._with_raw_response


class AdminAccountsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def associate_admin_account(
        self, x_amz_target: XAmzTargetOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, AssociateAdminAccountErrorBody]:
        """Sets a Firewall Manager default administrator account. The Firewall Manager default administrator account can
        manage third-party firewalls and has full administrative scope that allows administration of all policy types,
        accounts, organizational units, and Regions. This account must be a member account of the organization in
        Organizations whose resources you want to protect. For information about working with Firewall Manager
        administrator accounts, see Managing Firewall Manager administrators in the Firewall Manager Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#AssociateAdminAccount"),
            headers=[param[XAmzTargetOrStr]("X-Amz-Target", x_amz_target), param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=associate_admin_account_error_mapper,
            request_options=request_options,
        )

    def disassociate_admin_account(
        self,
        x_amz_target: XAmzTargetDisassociateAdminAccountOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DisassociateAdminAccountErrorBody]:
        """Disassociates an Firewall Manager administrator account. To set a different account as an Firewall Manager
        administrator, submit a PutAdminAccount request. To set an account as a default administrator account, you must
        submit an AssociateAdminAccount request. Disassociation of the default administrator account follows the first
        in, last out principle. If you are the default administrator, all Firewall Manager administrators within the
        organization must first disassociate their accounts before you can disassociate your account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DisassociateAdminAccount"),
            headers=[
                param[XAmzTargetDisassociateAdminAccountOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=disassociate_admin_account_error_mapper,
            request_options=request_options,
        )

    def get_admin_account(
        self, x_amz_target: XAmzTargetGetAdminAccountOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetAdminAccountErrorBody]:
        """Returns the Organizations account that is associated with Firewall Manager as the Firewall Manager default
        administrator.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetAdminAccount"),
            headers=[
                param[XAmzTargetGetAdminAccountOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_admin_account_error_mapper,
            request_options=request_options,
        )

    def list_admin_accounts_for_organization(
        self,
        x_amz_target: XAmzTargetListAdminAccountsForOrganizationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListAdminAccountsForOrganizationErrorBody]:
        """Returns a AdminAccounts object that lists the Firewall Manager administrators within the organization that
        are onboarded to Firewall Manager by AssociateAdminAccount. This operation can be called only from the
        organization's management account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListAdminAccountsForOrganization"),
            headers=[
                param[XAmzTargetListAdminAccountsForOrganizationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_admin_accounts_for_organization_error_mapper,
            request_options=request_options,
        )

    def put_admin_account(
        self, x_amz_target: XAmzTargetPutAdminAccountOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, PutAdminAccountErrorBody]:
        """Creates or updates an Firewall Manager administrator account. The account must be a member of the
        organization that was onboarded to Firewall Manager by AssociateAdminAccount. Only the organization's management
        account can create an Firewall Manager administrator account. When you create an Firewall Manager administrator
        account, the service checks to see if the account is already a delegated administrator within Organizations. If
        the account isn't a delegated administrator, Firewall Manager calls Organizations to delegate the account within
        Organizations. For more information about administrator accounts within Organizations, see Managing the Amazon
        Web Services Accounts in Your Organization.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#PutAdminAccount"),
            headers=[
                param[XAmzTargetPutAdminAccountOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=put_admin_account_error_mapper,
            request_options=request_options,
        )


class AsyncAdminAccountsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def associate_admin_account(
        self, x_amz_target: XAmzTargetOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, AssociateAdminAccountErrorBody]:
        """Sets a Firewall Manager default administrator account. The Firewall Manager default administrator account can
        manage third-party firewalls and has full administrative scope that allows administration of all policy types,
        accounts, organizational units, and Regions. This account must be a member account of the organization in
        Organizations whose resources you want to protect. For information about working with Firewall Manager
        administrator accounts, see Managing Firewall Manager administrators in the Firewall Manager Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#AssociateAdminAccount"),
            headers=[param[XAmzTargetOrStr]("X-Amz-Target", x_amz_target), param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=associate_admin_account_error_mapper,
            request_options=request_options,
        )

    async def disassociate_admin_account(
        self,
        x_amz_target: XAmzTargetDisassociateAdminAccountOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DisassociateAdminAccountErrorBody]:
        """Disassociates an Firewall Manager administrator account. To set a different account as an Firewall Manager
        administrator, submit a PutAdminAccount request. To set an account as a default administrator account, you must
        submit an AssociateAdminAccount request. Disassociation of the default administrator account follows the first
        in, last out principle. If you are the default administrator, all Firewall Manager administrators within the
        organization must first disassociate their accounts before you can disassociate your account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DisassociateAdminAccount"),
            headers=[
                param[XAmzTargetDisassociateAdminAccountOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=disassociate_admin_account_error_mapper,
            request_options=request_options,
        )

    async def get_admin_account(
        self, x_amz_target: XAmzTargetGetAdminAccountOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetAdminAccountErrorBody]:
        """Returns the Organizations account that is associated with Firewall Manager as the Firewall Manager default
        administrator.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetAdminAccount"),
            headers=[
                param[XAmzTargetGetAdminAccountOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_admin_account_error_mapper,
            request_options=request_options,
        )

    async def list_admin_accounts_for_organization(
        self,
        x_amz_target: XAmzTargetListAdminAccountsForOrganizationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListAdminAccountsForOrganizationErrorBody]:
        """Returns a AdminAccounts object that lists the Firewall Manager administrators within the organization that
        are onboarded to Firewall Manager by AssociateAdminAccount. This operation can be called only from the
        organization's management account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListAdminAccountsForOrganization"),
            headers=[
                param[XAmzTargetListAdminAccountsForOrganizationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_admin_accounts_for_organization_error_mapper,
            request_options=request_options,
        )

    async def put_admin_account(
        self, x_amz_target: XAmzTargetPutAdminAccountOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, PutAdminAccountErrorBody]:
        """Creates or updates an Firewall Manager administrator account. The account must be a member of the
        organization that was onboarded to Firewall Manager by AssociateAdminAccount. Only the organization's management
        account can create an Firewall Manager administrator account. When you create an Firewall Manager administrator
        account, the service checks to see if the account is already a delegated administrator within Organizations. If
        the account isn't a delegated administrator, Firewall Manager calls Organizations to delegate the account within
        Organizations. For more information about administrator accounts within Organizations, see Managing the Amazon
        Web Services Accounts in Your Organization.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#PutAdminAccount"),
            headers=[
                param[XAmzTargetPutAdminAccountOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=put_admin_account_error_mapper,
            request_options=request_options,
        )
