from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListPoliciesRequest(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If you specify a value for MaxResults and you have more PolicySummary objects than the number that you specify
    for MaxResults, Firewall Manager returns a NextToken value in the response that allows you to list another group of
    PolicySummary objects. For the second and subsequent ListPolicies requests, specify the value of NextToken from the
    previous response to get information about another batch of PolicySummary objects."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """Specifies the number of PolicySummary objects that you want Firewall Manager to return for this request. If you
    have more PolicySummary objects than the number that you specify for MaxResults, the response includes a NextToken
    value that you can use to get another batch of PolicySummary objects."""


class ListPoliciesRequestDict(TypedDict):
    next_token: NotRequired[str]
    max_results: NotRequired[int]
