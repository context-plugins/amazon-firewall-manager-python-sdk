from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetPolicy(str, Enum):
    AWSFMS_20180101_GET_POLICY = "AWSFMS_20180101.GetPolicy"

    __str__ = str.__str__


XAmzTargetGetPolicyOrStr: TypeAlias = Annotated[XAmzTargetGetPolicy | str, open_enum_validator(XAmzTargetGetPolicy)]
