from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetPutAppsList(str, Enum):
    AWSFMS_20180101_PUT_APPS_LIST = "AWSFMS_20180101.PutAppsList"

    __str__ = str.__str__


XAmzTargetPutAppsListOrStr: TypeAlias = Annotated[
    XAmzTargetPutAppsList | str, open_enum_validator(XAmzTargetPutAppsList)
]
