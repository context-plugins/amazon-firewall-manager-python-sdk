from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListResourceSets(str, Enum):
    AWSFMS_20180101_LIST_RESOURCE_SETS = "AWSFMS_20180101.ListResourceSets"

    __str__ = str.__str__


XAmzTargetListResourceSetsOrStr: TypeAlias = Annotated[
    XAmzTargetListResourceSets | str, open_enum_validator(XAmzTargetListResourceSets)
]
