from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListComplianceStatusRequest(SdkBaseModel):
    policy_id: str = Field(alias="PolicyId")
    """The ID of the Firewall Manager policy that you want the details for."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If you specify a value for MaxResults and you have more PolicyComplianceStatus objects than the number that you
    specify for MaxResults, Firewall Manager returns a NextToken value in the response that allows you to list another
    group of PolicyComplianceStatus objects. For the second and subsequent ListComplianceStatus requests, specify the
    value of NextToken from the previous response to get information about another batch of PolicyComplianceStatus
    objects."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """Specifies the number of PolicyComplianceStatus objects that you want Firewall Manager to return for this request.
    If you have more PolicyComplianceStatus objects than the number that you specify for MaxResults, the response
    includes a NextToken value that you can use to get another batch of PolicyComplianceStatus objects."""


class ListComplianceStatusRequestDict(TypedDict):
    policy_id: str
    next_token: NotRequired[str]
    max_results: NotRequired[int]
