from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .network_firewall_policy_description import NetworkFirewallPolicyDescription, NetworkFirewallPolicyDescriptionDict


class NetworkFirewallPolicyModifiedViolation(SdkBaseModel):
    violation_target: Optional[str] = Field(default=UNSET, alias="ViolationTarget")
    """The ID of the Network Firewall or VPC resource that's in violation."""

    current_policy_description: Optional[NetworkFirewallPolicyDescription] = Field(
        default=UNSET, alias="CurrentPolicyDescription"
    )
    expected_policy_description: Optional[NetworkFirewallPolicyDescription] = Field(
        default=UNSET, alias="ExpectedPolicyDescription"
    )


class NetworkFirewallPolicyModifiedViolationDict(TypedDict):
    violation_target: NotRequired[str]
    current_policy_description: NotRequired[NetworkFirewallPolicyDescriptionDict]
    expected_policy_description: NotRequired[NetworkFirewallPolicyDescriptionDict]
