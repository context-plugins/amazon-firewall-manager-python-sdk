from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class RuleAction(str, Enum):
    """Indicates whether to allow or deny the traffic that matches the rule."""

    ALLOW = "allow"
    DENY = "deny"

    __str__ = str.__str__


RuleActionOrStr: TypeAlias = Annotated[RuleAction | str, open_enum_validator(RuleAction)]
