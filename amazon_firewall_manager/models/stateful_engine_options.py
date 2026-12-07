from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.rule_order import RuleOrderOrStr
from .enums.stream_exception_policy import StreamExceptionPolicyOrStr


class StatefulEngineOptions(SdkBaseModel):
    rule_order: Optional[RuleOrderOrStr] = Field(default=UNSET, alias="RuleOrder")
    """Indicates how to manage the order of stateful rule evaluation for the policy. Stateful rules are provided to the
    rule engine as Suricata compatible strings, and Suricata evaluates them based on certain settings. For more
    information, see Evaluation order for stateful rules in the Network Firewall Developer Guide. Default:
    DEFAULT_ACTION_ORDER"""

    stream_exception_policy: Optional[StreamExceptionPolicyOrStr] = Field(default=UNSET, alias="StreamExceptionPolicy")
    """Indicates how Network Firewall should handle traffic when a network connection breaks midstream. DROP - Fail
    closed and drop all subsequent traffic going to the firewall. CONTINUE - Continue to apply rules to subsequent
    traffic without context from traffic before the break. This impacts the behavior of rules that depend on context.
    For example, with a stateful rule that drops HTTP traffic, Network Firewall won't match subsequent traffic because
    the it won't have the context from session initialization, which defines the application layer protocol as HTTP.
    However, a TCP-layer rule using a flow"""


class StatefulEngineOptionsDict(TypedDict):
    rule_order: NotRequired[RuleOrderOrStr]
    stream_exception_policy: NotRequired[StreamExceptionPolicyOrStr]
