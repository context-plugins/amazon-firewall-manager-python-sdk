from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetProtectionStatus(str, Enum):
    AWSFMS_20180101_GET_PROTECTION_STATUS = "AWSFMS_20180101.GetProtectionStatus"

    __str__ = str.__str__


XAmzTargetGetProtectionStatusOrStr: TypeAlias = Annotated[
    XAmzTargetGetProtectionStatus | str, open_enum_validator(XAmzTargetGetProtectionStatus)
]
