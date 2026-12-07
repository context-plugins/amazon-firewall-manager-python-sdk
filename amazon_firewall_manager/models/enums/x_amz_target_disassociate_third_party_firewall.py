from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDisassociateThirdPartyFirewall(str, Enum):
    AWSFMS_20180101_DISASSOCIATE_THIRD_PARTY_FIREWALL = "AWSFMS_20180101.DisassociateThirdPartyFirewall"

    __str__ = str.__str__


XAmzTargetDisassociateThirdPartyFirewallOrStr: TypeAlias = Annotated[
    XAmzTargetDisassociateThirdPartyFirewall | str, open_enum_validator(XAmzTargetDisassociateThirdPartyFirewall)
]
