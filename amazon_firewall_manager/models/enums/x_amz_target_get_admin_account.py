from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetAdminAccount(str, Enum):
    AWSFMS_20180101_GET_ADMIN_ACCOUNT = "AWSFMS_20180101.GetAdminAccount"

    __str__ = str.__str__


XAmzTargetGetAdminAccountOrStr: TypeAlias = Annotated[
    XAmzTargetGetAdminAccount | str, open_enum_validator(XAmzTargetGetAdminAccount)
]
