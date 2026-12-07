from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .network_acl_common_policy import NetworkAclCommonPolicy, NetworkAclCommonPolicyDict
from .network_firewall_policy import NetworkFirewallPolicy, NetworkFirewallPolicyDict
from .third_party_firewall_policy import ThirdPartyFirewallPolicy, ThirdPartyFirewallPolicyDict


class PolicyOption(SdkBaseModel):
    network_firewall_policy: Optional[NetworkFirewallPolicy] = Field(default=UNSET, alias="NetworkFirewallPolicy")
    third_party_firewall_policy: Optional[ThirdPartyFirewallPolicy] = Field(
        default=UNSET, alias="ThirdPartyFirewallPolicy"
    )
    network_acl_common_policy: Optional[NetworkAclCommonPolicy] = Field(default=UNSET, alias="NetworkAclCommonPolicy")


class PolicyOptionDict(TypedDict):
    network_firewall_policy: NotRequired[NetworkFirewallPolicyDict]
    third_party_firewall_policy: NotRequired[ThirdPartyFirewallPolicyDict]
    network_acl_common_policy: NotRequired[NetworkAclCommonPolicyDict]
