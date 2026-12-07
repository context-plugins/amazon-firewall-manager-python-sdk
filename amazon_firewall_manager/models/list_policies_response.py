from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .policy_summary import PolicySummary, PolicySummaryDict


class ListPoliciesResponse(SdkBaseModel):
    policy_list: Optional[list[PolicySummary]] = Field(default=UNSET, alias="PolicyList")
    """An array of PolicySummary objects."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If you have more PolicySummary objects than the number that you specified for MaxResults in the request, the
    response includes a NextToken value. To list more PolicySummary objects, submit another ListPolicies request, and
    specify the NextToken value from the response in the NextToken value in the next request."""


class ListPoliciesResponseDict(TypedDict):
    policy_list: NotRequired[list[PolicySummaryDict]]
    next_token: NotRequired[str]
