from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetFirewallManagementServiceAppsListApi(str, Enum):
    AWSFMS_20180101_DELETE_APPS_LIST = "AWSFMS_20180101.DeleteAppsList"

    __str__ = str.__str__


XAmzTargetFirewallManagementServiceAppsListApiOrStr: TypeAlias = Annotated[
    XAmzTargetFirewallManagementServiceAppsListApi | str,
    open_enum_validator(XAmzTargetFirewallManagementServiceAppsListApi),
]
