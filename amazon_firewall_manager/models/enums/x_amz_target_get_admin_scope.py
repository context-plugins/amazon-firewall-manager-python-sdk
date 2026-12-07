from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetAdminScope(str, Enum):
    AWSFMS_20180101_GET_ADMIN_SCOPE = "AWSFMS_20180101.GetAdminScope"

    __str__ = str.__str__


XAmzTargetGetAdminScopeOrStr: TypeAlias = Annotated[
    XAmzTargetGetAdminScope | str, open_enum_validator(XAmzTargetGetAdminScope)
]
