from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteResourceSet(str, Enum):
    AWSFMS_20180101_DELETE_RESOURCE_SET = "AWSFMS_20180101.DeleteResourceSet"

    __str__ = str.__str__


XAmzTargetDeleteResourceSetOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteResourceSet | str, open_enum_validator(XAmzTargetDeleteResourceSet)
]
