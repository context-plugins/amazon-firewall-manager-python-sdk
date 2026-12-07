from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class RoleStatus(str, Enum):
    """The status of the account that you set as the Firewall Manager default administrator."""

    READY = "READY"
    CREATING = "CREATING"
    PENDING_DELETION = "PENDING_DELETION"
    DELETING = "DELETING"
    DELETED = "DELETED"

    __str__ = str.__str__


RoleStatusOrStr: TypeAlias = Annotated[RoleStatus | str, open_enum_validator(RoleStatus)]
