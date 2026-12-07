from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetPutProtocolsList(str, Enum):
    AWSFMS_20180101_PUT_PROTOCOLS_LIST = "AWSFMS_20180101.PutProtocolsList"

    __str__ = str.__str__


XAmzTargetPutProtocolsListOrStr: TypeAlias = Annotated[
    XAmzTargetPutProtocolsList | str, open_enum_validator(XAmzTargetPutProtocolsList)
]
