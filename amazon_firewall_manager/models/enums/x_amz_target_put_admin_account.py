from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetPutAdminAccount(str, Enum):
    AWSFMS_20180101_PUT_ADMIN_ACCOUNT = "AWSFMS_20180101.PutAdminAccount"

    __str__ = str.__str__


XAmzTargetPutAdminAccountOrStr: TypeAlias = Annotated[
    XAmzTargetPutAdminAccount | str, open_enum_validator(XAmzTargetPutAdminAccount)
]
