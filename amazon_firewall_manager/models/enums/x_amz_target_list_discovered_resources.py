from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListDiscoveredResources(str, Enum):
    AWSFMS_20180101_LIST_DISCOVERED_RESOURCES = "AWSFMS_20180101.ListDiscoveredResources"

    __str__ = str.__str__


XAmzTargetListDiscoveredResourcesOrStr: TypeAlias = Annotated[
    XAmzTargetListDiscoveredResources | str, open_enum_validator(XAmzTargetListDiscoveredResources)
]
