from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Reason(str, Enum):
    """The reason the resource's association could not be updated."""

    NOT_VALID_ARN = "NOT_VALID_ARN"
    NOT_VALID_PARTITION = "NOT_VALID_PARTITION"
    NOT_VALID_REGION = "NOT_VALID_REGION"
    NOT_VALID_SERVICE = "NOT_VALID_SERVICE"
    NOT_VALID_RESOURCE_TYPE = "NOT_VALID_RESOURCE_TYPE"
    NOT_VALID_ACCOUNT_ID = "NOT_VALID_ACCOUNT_ID"

    __str__ = str.__str__


ReasonOrStr: TypeAlias = Annotated[Reason | str, open_enum_validator(Reason)]
