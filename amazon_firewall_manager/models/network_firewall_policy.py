from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.firewall_deployment_model import FirewallDeploymentModelOrStr


class NetworkFirewallPolicy(SdkBaseModel):
    firewall_deployment_model: Optional[FirewallDeploymentModelOrStr] = Field(
        default=UNSET, alias="FirewallDeploymentModel"
    )
    """Defines the deployment model to use for the firewall policy. To use a distributed model, set PolicyOption to
    NULL."""


class NetworkFirewallPolicyDict(TypedDict):
    firewall_deployment_model: NotRequired[FirewallDeploymentModelOrStr]
