from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListMemberAccountsRequest(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If you specify a value for MaxResults and you have more account IDs than the number that you specify for
    MaxResults, Firewall Manager returns a NextToken value in the response that allows you to list another group of IDs.
    For the second and subsequent ListMemberAccountsRequest requests, specify the value of NextToken from the previous
    response to get information about another batch of member account IDs."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """Specifies the number of member account IDs that you want Firewall Manager to return for this request. If you have
    more IDs than the number that you specify for MaxResults, the response includes a NextToken value that you can use
    to get another batch of member account IDs."""


class ListMemberAccountsRequestDict(TypedDict):
    next_token: NotRequired[str]
    max_results: NotRequired[int]
