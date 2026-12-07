from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetFirewallManagementServiceNotificationChannelApi(str, Enum):
    AWSFMS_20180101_DELETE_NOTIFICATION_CHANNEL = "AWSFMS_20180101.DeleteNotificationChannel"

    __str__ = str.__str__


XAmzTargetFirewallManagementServiceNotificationChannelApiOrStr: TypeAlias = Annotated[
    XAmzTargetFirewallManagementServiceNotificationChannelApi | str,
    open_enum_validator(XAmzTargetFirewallManagementServiceNotificationChannelApi),
]
