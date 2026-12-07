from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ThirdPartyFirewall(str, Enum):
    """The name of the third-party firewall vendor."""

    PALO_ALTO_NETWORKS_CLOUD_NGFW = "PALO_ALTO_NETWORKS_CLOUD_NGFW"
    FORTIGATE_CLOUD_NATIVE_FIREWALL = "FORTIGATE_CLOUD_NATIVE_FIREWALL"

    __str__ = str.__str__


ThirdPartyFirewallOrStr: TypeAlias = Annotated[ThirdPartyFirewall | str, open_enum_validator(ThirdPartyFirewall)]
