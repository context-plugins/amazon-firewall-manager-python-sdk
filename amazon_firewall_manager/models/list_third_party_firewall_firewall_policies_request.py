from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.third_party_firewall import ThirdPartyFirewallOrStr


class ListThirdPartyFirewallFirewallPoliciesRequest(SdkBaseModel):
    third_party_firewall: ThirdPartyFirewallOrStr = Field(alias="ThirdPartyFirewall")
    """The name of the third-party firewall vendor."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If the previous response included a NextToken element, the specified third-party firewall vendor is associated
    with more third-party firewall policies. To get more third-party firewall policies, submit another
    ListThirdPartyFirewallFirewallPoliciesRequest request. For the value of NextToken, specify the value of NextToken
    from the previous response. If the previous response didn't include a NextToken element, there are no more
    third-party firewall policies to get."""

    max_results: int = Field(alias="MaxResults")
    """The maximum number of third-party firewall policies that you want Firewall Manager to return. If the specified
    third-party firewall vendor is associated with more than MaxResults firewall policies, the response includes a
    NextToken element. NextToken contains an encrypted token that identifies the first third-party firewall policies
    that Firewall Manager will return if you submit another request."""


class ListThirdPartyFirewallFirewallPoliciesRequestDict(TypedDict):
    third_party_firewall: ThirdPartyFirewallOrStr
    next_token: NotRequired[str]
    max_results: int
