from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetFirewallManagementServiceMemberAccountsApi(str, Enum):
    AWSFMS_20180101_LIST_MEMBER_ACCOUNTS = "AWSFMS_20180101.ListMemberAccounts"

    __str__ = str.__str__


XAmzTargetFirewallManagementServiceMemberAccountsApiOrStr: TypeAlias = Annotated[
    XAmzTargetFirewallManagementServiceMemberAccountsApi | str,
    open_enum_validator(XAmzTargetFirewallManagementServiceMemberAccountsApi),
]
