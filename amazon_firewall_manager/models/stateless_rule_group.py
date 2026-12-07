from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class StatelessRuleGroup(SdkBaseModel):
    rule_group_name: Optional[str] = Field(default=UNSET, alias="RuleGroupName")
    """The name of the rule group."""

    resource_id: Optional[str] = Field(default=UNSET, alias="ResourceId")
    """The resource ID of the rule group."""

    priority: Optional[int] = Field(default=UNSET, alias="Priority")
    """The priority of the rule group. Network Firewall evaluates the stateless rule groups in a firewall policy
    starting from the lowest priority setting."""


class StatelessRuleGroupDict(TypedDict):
    rule_group_name: NotRequired[str]
    resource_id: NotRequired[str]
    priority: NotRequired[int]
