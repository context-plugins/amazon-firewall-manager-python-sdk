from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StreamExceptionPolicy(str, Enum):
    """Indicates how Network Firewall should handle traffic when a network connection breaks midstream. DROP - Fail
    closed and drop all subsequent traffic going to the firewall. CONTINUE - Continue to apply rules to subsequent
    traffic without context from traffic before the break. This impacts the behavior of rules that depend on context.
    For example, with a stateful rule that drops HTTP traffic, Network Firewall won't match subsequent traffic because
    the it won't have the context from session initialization, which defines the application layer protocol as HTTP.
    However, a TCP-layer rule using a flow"""

    DROP = "DROP"
    CONTINUE = "CONTINUE"
    REJECT = "REJECT"
    FMS_IGNORE = "FMS_IGNORE"

    __str__ = str.__str__


StreamExceptionPolicyOrStr: TypeAlias = Annotated[
    StreamExceptionPolicy | str, open_enum_validator(StreamExceptionPolicy)
]
