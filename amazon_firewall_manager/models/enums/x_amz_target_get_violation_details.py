from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetViolationDetails(str, Enum):
    AWSFMS_20180101_GET_VIOLATION_DETAILS = "AWSFMS_20180101.GetViolationDetails"

    __str__ = str.__str__


XAmzTargetGetViolationDetailsOrStr: TypeAlias = Annotated[
    XAmzTargetGetViolationDetails | str, open_enum_validator(XAmzTargetGetViolationDetails)
]
