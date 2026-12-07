from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetPutPolicy(str, Enum):
    AWSFMS_20180101_PUT_POLICY = "AWSFMS_20180101.PutPolicy"

    __str__ = str.__str__


XAmzTargetPutPolicyOrStr: TypeAlias = Annotated[XAmzTargetPutPolicy | str, open_enum_validator(XAmzTargetPutPolicy)]
