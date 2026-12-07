from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetAppsList(str, Enum):
    AWSFMS_20180101_GET_APPS_LIST = "AWSFMS_20180101.GetAppsList"

    __str__ = str.__str__


XAmzTargetGetAppsListOrStr: TypeAlias = Annotated[
    XAmzTargetGetAppsList | str, open_enum_validator(XAmzTargetGetAppsList)
]
