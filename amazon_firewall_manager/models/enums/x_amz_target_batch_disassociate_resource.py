from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetBatchDisassociateResource(str, Enum):
    AWSFMS_20180101_BATCH_DISASSOCIATE_RESOURCE = "AWSFMS_20180101.BatchDisassociateResource"

    __str__ = str.__str__


XAmzTargetBatchDisassociateResourceOrStr: TypeAlias = Annotated[
    XAmzTargetBatchDisassociateResource | str, open_enum_validator(XAmzTargetBatchDisassociateResource)
]
