from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class FirewallDeploymentModelThirdPartyFirewallPolicy(str, Enum):
    """Defines the deployment model to use for the third-party firewall policy."""

    CENTRALIZED = "CENTRALIZED"
    DISTRIBUTED = "DISTRIBUTED"

    __str__ = str.__str__


FirewallDeploymentModelThirdPartyFirewallPolicyOrStr: TypeAlias = Annotated[
    FirewallDeploymentModelThirdPartyFirewallPolicy | str,
    open_enum_validator(FirewallDeploymentModelThirdPartyFirewallPolicy),
]
