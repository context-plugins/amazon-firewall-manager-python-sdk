from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.firewall_deployment_model_third_party_firewall_policy import (
    FirewallDeploymentModelThirdPartyFirewallPolicyOrStr,
)


class ThirdPartyFirewallPolicy(SdkBaseModel):
    firewall_deployment_model: Optional[FirewallDeploymentModelThirdPartyFirewallPolicyOrStr] = Field(
        default=UNSET, alias="FirewallDeploymentModel"
    )
    """Defines the deployment model to use for the third-party firewall policy."""


class ThirdPartyFirewallPolicyDict(TypedDict):
    firewall_deployment_model: NotRequired[FirewallDeploymentModelThirdPartyFirewallPolicyOrStr]
