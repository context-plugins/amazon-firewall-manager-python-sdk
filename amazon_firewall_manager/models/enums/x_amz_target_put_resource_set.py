from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetPutResourceSet(str, Enum):
    AWSFMS_20180101_PUT_RESOURCE_SET = "AWSFMS_20180101.PutResourceSet"

    __str__ = str.__str__


XAmzTargetPutResourceSetOrStr: TypeAlias = Annotated[
    XAmzTargetPutResourceSet | str, open_enum_validator(XAmzTargetPutResourceSet)
]
