from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetPutNotificationChannel(str, Enum):
    AWSFMS_20180101_PUT_NOTIFICATION_CHANNEL = "AWSFMS_20180101.PutNotificationChannel"

    __str__ = str.__str__


XAmzTargetPutNotificationChannelOrStr: TypeAlias = Annotated[
    XAmzTargetPutNotificationChannel | str, open_enum_validator(XAmzTargetPutNotificationChannel)
]
