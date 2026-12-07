from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListAdminsManagingAccount(str, Enum):
    AWSFMS_20180101_LIST_ADMINS_MANAGING_ACCOUNT = "AWSFMS_20180101.ListAdminsManagingAccount"

    __str__ = str.__str__


XAmzTargetListAdminsManagingAccountOrStr: TypeAlias = Annotated[
    XAmzTargetListAdminsManagingAccount | str, open_enum_validator(XAmzTargetListAdminsManagingAccount)
]
