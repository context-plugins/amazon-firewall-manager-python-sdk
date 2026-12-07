from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListPolicies(str, Enum):
    AWSFMS_20180101_LIST_POLICIES = "AWSFMS_20180101.ListPolicies"

    __str__ = str.__str__


XAmzTargetListPoliciesOrStr: TypeAlias = Annotated[
    XAmzTargetListPolicies | str, open_enum_validator(XAmzTargetListPolicies)
]
