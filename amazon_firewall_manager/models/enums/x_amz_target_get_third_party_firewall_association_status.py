from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetThirdPartyFirewallAssociationStatus(str, Enum):
    AWSFMS_20180101_GET_THIRD_PARTY_FIREWALL_ASSOCIATION_STATUS = "AWSFMS_20180101.GetThirdPartyFirewallAssociationStatus"

    __str__ = str.__str__


XAmzTargetGetThirdPartyFirewallAssociationStatusOrStr: TypeAlias = Annotated[
    XAmzTargetGetThirdPartyFirewallAssociationStatus | str,
    open_enum_validator(XAmzTargetGetThirdPartyFirewallAssociationStatus),
]
