from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetProtocolsList(str, Enum):
    AWSFMS_20180101_GET_PROTOCOLS_LIST = "AWSFMS_20180101.GetProtocolsList"

    __str__ = str.__str__


XAmzTargetGetProtocolsListOrStr: TypeAlias = Annotated[
    XAmzTargetGetProtocolsList | str, open_enum_validator(XAmzTargetGetProtocolsList)
]
