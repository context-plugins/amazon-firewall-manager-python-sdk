from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ThirdPartyFirewallFirewallPolicy(SdkBaseModel):
    firewall_policy_id: Optional[str] = Field(default=UNSET, alias="FirewallPolicyId")
    """The ID of the specified firewall policy."""

    firewall_policy_name: Optional[str] = Field(default=UNSET, alias="FirewallPolicyName")
    """The name of the specified firewall policy."""


class ThirdPartyFirewallFirewallPolicyDict(TypedDict):
    firewall_policy_id: NotRequired[str]
    firewall_policy_name: NotRequired[str]
