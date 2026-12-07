from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetFirewallManagementServiceResourcesApi(str, Enum):
    AWSFMS_20180101_BATCH_ASSOCIATE_RESOURCE = "AWSFMS_20180101.BatchAssociateResource"

    __str__ = str.__str__


XAmzTargetFirewallManagementServiceResourcesApiOrStr: TypeAlias = Annotated[
    XAmzTargetFirewallManagementServiceResourcesApi | str,
    open_enum_validator(XAmzTargetFirewallManagementServiceResourcesApi),
]
