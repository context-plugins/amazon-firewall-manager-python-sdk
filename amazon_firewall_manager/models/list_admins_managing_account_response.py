from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListAdminsManagingAccountResponse(SdkBaseModel):
    admin_accounts: Optional[list[str]] = Field(default=UNSET, alias="AdminAccounts")
    """The list of accounts who manage member accounts within their AdminScope."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """When you request a list of objects with a MaxResults setting, if the number of objects that are still available
    for retrieval exceeds the maximum you requested, Firewall Manager returns a NextToken value in the response. To
    retrieve the next batch of objects, use the token returned from the prior request in your next request."""


class ListAdminsManagingAccountResponseDict(TypedDict):
    admin_accounts: NotRequired[list[str]]
    next_token: NotRequired[str]
