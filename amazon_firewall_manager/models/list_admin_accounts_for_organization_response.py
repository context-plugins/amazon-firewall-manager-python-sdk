from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .admin_account_summary import AdminAccountSummary, AdminAccountSummaryDict


class ListAdminAccountsForOrganizationResponse(SdkBaseModel):
    admin_accounts: Optional[list[AdminAccountSummary]] = Field(default=UNSET, alias="AdminAccounts")
    """A list of Firewall Manager administrator accounts within the organization that were onboarded as administrators
    by AssociateAdminAccount or PutAdminAccount."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """When you request a list of objects with a MaxResults setting, if the number of objects that are still available
    for retrieval exceeds the maximum you requested, Firewall Manager returns a NextToken value in the response. To
    retrieve the next batch of objects, use the token returned from the prior request in your next request."""


class ListAdminAccountsForOrganizationResponseDict(TypedDict):
    admin_accounts: NotRequired[list[AdminAccountSummaryDict]]
    next_token: NotRequired[str]
