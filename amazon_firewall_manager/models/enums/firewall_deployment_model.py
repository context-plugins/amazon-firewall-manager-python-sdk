from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class FirewallDeploymentModel(str, Enum):
    """Defines the deployment model to use for the firewall policy. To use a distributed model, set PolicyOption to
    NULL."""

    CENTRALIZED = "CENTRALIZED"
    DISTRIBUTED = "DISTRIBUTED"

    __str__ = str.__str__


FirewallDeploymentModelOrStr: TypeAlias = Annotated[
    FirewallDeploymentModel | str, open_enum_validator(FirewallDeploymentModel)
]
