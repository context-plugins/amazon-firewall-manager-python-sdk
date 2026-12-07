from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetFirewallManagementServiceOperationsApi(str, Enum):
    AWSFMS_20180101_ASSOCIATE_THIRD_PARTY_FIREWALL = "AWSFMS_20180101.AssociateThirdPartyFirewall"

    __str__ = str.__str__


XAmzTargetFirewallManagementServiceOperationsApiOrStr: TypeAlias = Annotated[
    XAmzTargetFirewallManagementServiceOperationsApi | str,
    open_enum_validator(XAmzTargetFirewallManagementServiceOperationsApi),
]
