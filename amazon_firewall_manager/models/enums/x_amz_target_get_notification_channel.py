from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetNotificationChannel(str, Enum):
    AWSFMS_20180101_GET_NOTIFICATION_CHANNEL = "AWSFMS_20180101.GetNotificationChannel"

    __str__ = str.__str__


XAmzTargetGetNotificationChannelOrStr: TypeAlias = Annotated[
    XAmzTargetGetNotificationChannel | str, open_enum_validator(XAmzTargetGetNotificationChannel)
]
