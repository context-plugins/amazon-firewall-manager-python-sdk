from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListResourceSetResources(str, Enum):
    AWSFMS_20180101_LIST_RESOURCE_SET_RESOURCES = "AWSFMS_20180101.ListResourceSetResources"

    __str__ = str.__str__


XAmzTargetListResourceSetResourcesOrStr: TypeAlias = Annotated[
    XAmzTargetListResourceSetResources | str, open_enum_validator(XAmzTargetListResourceSetResources)
]
