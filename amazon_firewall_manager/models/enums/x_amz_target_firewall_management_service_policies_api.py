from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetFirewallManagementServicePoliciesApi(str, Enum):
    AWSFMS_20180101_DELETE_POLICY = "AWSFMS_20180101.DeletePolicy"

    __str__ = str.__str__


XAmzTargetFirewallManagementServicePoliciesApiOrStr: TypeAlias = Annotated[
    XAmzTargetFirewallManagementServicePoliciesApi | str,
    open_enum_validator(XAmzTargetFirewallManagementServicePoliciesApi),
]
