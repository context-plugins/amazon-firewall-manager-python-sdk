from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .third_party_firewall_firewall_policy import ThirdPartyFirewallFirewallPolicy, ThirdPartyFirewallFirewallPolicyDict


class ListThirdPartyFirewallFirewallPoliciesResponse(SdkBaseModel):
    third_party_firewall_firewall_policies: Optional[list[ThirdPartyFirewallFirewallPolicy]] = Field(
        default=UNSET, alias="ThirdPartyFirewallFirewallPolicies"
    )
    """A list that contains one ThirdPartyFirewallFirewallPolicies element for each third-party firewall policies that
    the specified third-party firewall vendor is associated with. Each ThirdPartyFirewallFirewallPolicies element
    contains the firewall policy name and ID."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The value that you will use for NextToken in the next ListThirdPartyFirewallFirewallPolicies request."""


class ListThirdPartyFirewallFirewallPoliciesResponseDict(TypedDict):
    third_party_firewall_firewall_policies: NotRequired[list[ThirdPartyFirewallFirewallPolicyDict]]
    next_token: NotRequired[str]
