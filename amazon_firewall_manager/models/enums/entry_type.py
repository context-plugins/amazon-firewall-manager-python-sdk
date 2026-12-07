from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class EntryType(str, Enum):
    """Specifies whether the entry is managed by Firewall Manager or by a user, and, for Firewall Manager-managed
    entries, specifies whether the entry is among those that run first in the network ACL or those that run last."""

    FMS_MANAGED_FIRST_ENTRY = "FMS_MANAGED_FIRST_ENTRY"
    FMS_MANAGED_LAST_ENTRY = "FMS_MANAGED_LAST_ENTRY"
    CUSTOM_ENTRY = "CUSTOM_ENTRY"

    __str__ = str.__str__


EntryTypeOrStr: TypeAlias = Annotated[EntryType | str, open_enum_validator(EntryType)]
