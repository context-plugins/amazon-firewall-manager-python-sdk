from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListComplianceStatus(str, Enum):
    AWSFMS_20180101_LIST_COMPLIANCE_STATUS = "AWSFMS_20180101.ListComplianceStatus"

    __str__ = str.__str__


XAmzTargetListComplianceStatusOrStr: TypeAlias = Annotated[
    XAmzTargetListComplianceStatus | str, open_enum_validator(XAmzTargetListComplianceStatus)
]
