from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetFirewallManagementServiceProtocolsListApi(str, Enum):
    AWSFMS_20180101_DELETE_PROTOCOLS_LIST = "AWSFMS_20180101.DeleteProtocolsList"

    __str__ = str.__str__


XAmzTargetFirewallManagementServiceProtocolsListApiOrStr: TypeAlias = Annotated[
    XAmzTargetFirewallManagementServiceProtocolsListApi | str,
    open_enum_validator(XAmzTargetFirewallManagementServiceProtocolsListApi),
]
