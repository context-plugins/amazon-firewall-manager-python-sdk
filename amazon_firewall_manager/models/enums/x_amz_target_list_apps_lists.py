from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListAppsLists(str, Enum):
    AWSFMS_20180101_LIST_APPS_LISTS = "AWSFMS_20180101.ListAppsLists"

    __str__ = str.__str__


XAmzTargetListAppsListsOrStr: TypeAlias = Annotated[
    XAmzTargetListAppsLists | str, open_enum_validator(XAmzTargetListAppsLists)
]
