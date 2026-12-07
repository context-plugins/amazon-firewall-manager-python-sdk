from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .discovered_resource import DiscoveredResource, DiscoveredResourceDict


class ListDiscoveredResourcesResponse(SdkBaseModel):
    items: Optional[list[DiscoveredResource]] = Field(default=UNSET, alias="Items")
    """Details of the resources that were discovered."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """When you request a list of objects with a MaxResults setting, if the number of objects that are still available
    for retrieval exceeds the maximum you requested, Firewall Manager returns a NextToken value in the response. To
    retrieve the next batch of objects, use the token returned from the prior request in your next request."""


class ListDiscoveredResourcesResponseDict(TypedDict):
    items: NotRequired[list[DiscoveredResourceDict]]
    next_token: NotRequired[str]
