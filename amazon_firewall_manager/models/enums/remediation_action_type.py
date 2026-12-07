from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class RemediationActionType(str, Enum):
    """The remediation action that will be performed."""

    REMOVE = "REMOVE"
    MODIFY = "MODIFY"

    __str__ = str.__str__


RemediationActionTypeOrStr: TypeAlias = Annotated[
    RemediationActionType | str, open_enum_validator(RemediationActionType)
]
