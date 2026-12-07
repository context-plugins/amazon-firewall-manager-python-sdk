from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ResourceSetStatus(str, Enum):
    """Indicates whether the resource set is in or out of an admin's Region scope. ACTIVE - The administrator can manage
    and delete the resource set. OUT_OF_ADMIN_SCOPE - The administrator can view the resource set, but they can't edit
    or delete the resource set. Existing protections stay in place. Any new resource that come into scope of the
    resource set won't be protected."""

    ACTIVE = "ACTIVE"
    OUT_OF_ADMIN_SCOPE = "OUT_OF_ADMIN_SCOPE"

    __str__ = str.__str__


ResourceSetStatusOrStr: TypeAlias = Annotated[ResourceSetStatus | str, open_enum_validator(ResourceSetStatus)]
