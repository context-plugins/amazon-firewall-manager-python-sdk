from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetFirewallManagementServiceComplianceApi(str, Enum):
    AWSFMS_20180101_GET_COMPLIANCE_DETAIL = "AWSFMS_20180101.GetComplianceDetail"

    __str__ = str.__str__


XAmzTargetFirewallManagementServiceComplianceApiOrStr: TypeAlias = Annotated[
    XAmzTargetFirewallManagementServiceComplianceApi | str,
    open_enum_validator(XAmzTargetFirewallManagementServiceComplianceApi),
]
