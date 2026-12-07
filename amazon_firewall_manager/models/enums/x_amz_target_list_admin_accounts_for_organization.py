from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListAdminAccountsForOrganization(str, Enum):
    AWSFMS_20180101_LIST_ADMIN_ACCOUNTS_FOR_ORGANIZATION = "AWSFMS_20180101.ListAdminAccountsForOrganization"

    __str__ = str.__str__


XAmzTargetListAdminAccountsForOrganizationOrStr: TypeAlias = Annotated[
    XAmzTargetListAdminAccountsForOrganization | str, open_enum_validator(XAmzTargetListAdminAccountsForOrganization)
]
