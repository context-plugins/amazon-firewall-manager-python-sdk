from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListProtocolsListsRequest(SdkBaseModel):
    default_lists: Optional[bool] = Field(default=UNSET, alias="DefaultLists")
    """Specifies whether the lists to retrieve are default lists owned by Firewall Manager."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If you specify a value for MaxResults in your list request, and you have more objects than the maximum, Firewall
    Manager returns this token in the response. For all but the first request, you provide the token returned by the
    prior request in the request parameters, to retrieve the next batch of objects."""

    max_results: int = Field(alias="MaxResults")
    """The maximum number of objects that you want Firewall Manager to return for this request. If more objects are
    available, in the response, Firewall Manager provides a NextToken value that you can use in a subsequent call to get
    the next batch of objects. If you don't specify this, Firewall Manager returns all available objects."""


class ListProtocolsListsRequestDict(TypedDict):
    default_lists: NotRequired[bool]
    next_token: NotRequired[str]
    max_results: int
