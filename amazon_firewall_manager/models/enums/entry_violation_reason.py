from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class EntryViolationReason(str, Enum):
    MISSING_EXPECTED_ENTRY = "MISSING_EXPECTED_ENTRY"
    INCORRECT_ENTRY_ORDER = "INCORRECT_ENTRY_ORDER"
    ENTRY_CONFLICT = "ENTRY_CONFLICT"

    __str__ = str.__str__


EntryViolationReasonOrStr: TypeAlias = Annotated[EntryViolationReason | str, open_enum_validator(EntryViolationReason)]
