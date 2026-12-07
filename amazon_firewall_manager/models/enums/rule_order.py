from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class RuleOrder(str, Enum):
    """Indicates how to manage the order of stateful rule evaluation for the policy. Stateful rules are provided to the
    rule engine as Suricata compatible strings, and Suricata evaluates them based on certain settings. For more
    information, see Evaluation order for stateful rules in the Network Firewall Developer Guide. Default:
    DEFAULT_ACTION_ORDER"""

    STRICT_ORDER = "STRICT_ORDER"
    DEFAULT_ACTION_ORDER = "DEFAULT_ACTION_ORDER"

    __str__ = str.__str__


RuleOrderOrStr: TypeAlias = Annotated[RuleOrder | str, open_enum_validator(RuleOrder)]
