from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetResourceSet(str, Enum):
    AWSFMS_20180101_GET_RESOURCE_SET = "AWSFMS_20180101.GetResourceSet"

    __str__ = str.__str__


XAmzTargetGetResourceSetOrStr: TypeAlias = Annotated[
    XAmzTargetGetResourceSet | str, open_enum_validator(XAmzTargetGetResourceSet)
]
