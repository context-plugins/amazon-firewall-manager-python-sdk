from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListDiscoveredResourcesRequest(SdkBaseModel):
    member_account_ids: list[str] = Field(alias="MemberAccountIds")
    """The Amazon Web Services account IDs to discover resources in. Only one account is supported per request. The
    account must be a member of your organization."""

    resource_type: str = Field(alias="ResourceType")
    """The type of resources to discover."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of objects that you want Firewall Manager to return for this request. If more objects are
    available, in the response, Firewall Manager provides a NextToken value that you can use in a subsequent call to get
    the next batch of objects."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """When you request a list of objects with a MaxResults setting, if the number of objects that are still available
    for retrieval exceeds the maximum you requested, Firewall Manager returns a NextToken value in the response. To
    retrieve the next batch of objects, use the token returned from the prior request in your next request."""


class ListDiscoveredResourcesRequestDict(TypedDict):
    member_account_ids: list[str]
    resource_type: str
    max_results: NotRequired[int]
    next_token: NotRequired[str]
