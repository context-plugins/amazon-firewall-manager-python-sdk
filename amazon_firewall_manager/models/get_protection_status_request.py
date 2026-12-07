from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class GetProtectionStatusRequest(SdkBaseModel):
    policy_id: str = Field(alias="PolicyId")
    """The ID of the policy for which you want to get the attack information."""

    member_account_id: Optional[str] = Field(default=UNSET, alias="MemberAccountId")
    """The Amazon Web Services account that is in scope of the policy that you want to get the details for."""

    start_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="StartTime")
    """The start of the time period to query for the attacks. This is a timestamp type. The request syntax listing
    indicates a number type because the default used by Firewall Manager is Unix time in seconds. However, any valid
    timestamp format is allowed."""

    end_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="EndTime")
    """The end of the time period to query for the attacks. This is a timestamp type. The request syntax listing
    indicates a number type because the default used by Firewall Manager is Unix time in seconds. However, any valid
    timestamp format is allowed."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If you specify a value for MaxResults and you have more objects than the number that you specify for MaxResults,
    Firewall Manager returns a NextToken value in the response, which you can use to retrieve another group of objects.
    For the second and subsequent GetProtectionStatus requests, specify the value of NextToken from the previous
    response to get information about another batch of objects."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """Specifies the number of objects that you want Firewall Manager to return for this request. If you have more
    objects than the number that you specify for MaxResults, the response includes a NextToken value that you can use to
    get another batch of objects."""


class GetProtectionStatusRequestDict(TypedDict):
    policy_id: str
    member_account_id: NotRequired[str]
    start_time: NotRequired[RFC3339DateTime]
    end_time: NotRequired[RFC3339DateTime]
    next_token: NotRequired[str]
    max_results: NotRequired[int]
