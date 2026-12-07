from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PolicyStatus(str, Enum):
    """Indicates whether the policy is in or out of an admin's policy or Region scope. ACTIVE - The administrator can
    manage and delete the policy. OUT_OF_ADMIN_SCOPE - The administrator can view the policy, but they can't edit or
    delete the policy. Existing policy protections stay in place. Any new resources that come into scope of the policy
    won't be protected."""

    ACTIVE = "ACTIVE"
    OUT_OF_ADMIN_SCOPE = "OUT_OF_ADMIN_SCOPE"

    __str__ = str.__str__


PolicyStatusOrStr: TypeAlias = Annotated[PolicyStatus | str, open_enum_validator(PolicyStatus)]
