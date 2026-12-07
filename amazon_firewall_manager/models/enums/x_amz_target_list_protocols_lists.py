from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListProtocolsLists(str, Enum):
    AWSFMS_20180101_LIST_PROTOCOLS_LISTS = "AWSFMS_20180101.ListProtocolsLists"

    __str__ = str.__str__


XAmzTargetListProtocolsListsOrStr: TypeAlias = Annotated[
    XAmzTargetListProtocolsLists | str, open_enum_validator(XAmzTargetListProtocolsLists)
]
