from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDisassociateAdminAccount(str, Enum):
    AWSFMS_20180101_DISASSOCIATE_ADMIN_ACCOUNT = "AWSFMS_20180101.DisassociateAdminAccount"

    __str__ = str.__str__


XAmzTargetDisassociateAdminAccountOrStr: TypeAlias = Annotated[
    XAmzTargetDisassociateAdminAccount | str, open_enum_validator(XAmzTargetDisassociateAdminAccount)
]
