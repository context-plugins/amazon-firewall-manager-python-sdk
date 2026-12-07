from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .policy_compliance_status import PolicyComplianceStatus, PolicyComplianceStatusDict


class ListComplianceStatusResponse(SdkBaseModel):
    policy_compliance_status_list: Optional[list[PolicyComplianceStatus]] = Field(
        default=UNSET, alias="PolicyComplianceStatusList"
    )
    """An array of PolicyComplianceStatus objects."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If you have more PolicyComplianceStatus objects than the number that you specified for MaxResults in the request,
    the response includes a NextToken value. To list more PolicyComplianceStatus objects, submit another
    ListComplianceStatus request, and specify the NextToken value from the response in the NextToken value in the next
    request."""


class ListComplianceStatusResponseDict(TypedDict):
    policy_compliance_status_list: NotRequired[list[PolicyComplianceStatusDict]]
    next_token: NotRequired[str]
