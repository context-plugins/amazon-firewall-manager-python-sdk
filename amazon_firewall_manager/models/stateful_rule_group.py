from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .network_firewall_stateful_rule_group_override import (
    NetworkFirewallStatefulRuleGroupOverride,
    NetworkFirewallStatefulRuleGroupOverrideDict,
)


class StatefulRuleGroup(SdkBaseModel):
    rule_group_name: Optional[str] = Field(default=UNSET, alias="RuleGroupName")
    """The name of the rule group."""

    resource_id: Optional[str] = Field(default=UNSET, alias="ResourceId")
    """The resource ID of the rule group."""

    priority: Optional[int] = Field(default=UNSET, alias="Priority")
    """An integer setting that indicates the order in which to run the stateful rule groups in a single Network Firewall
    firewall policy. This setting only applies to firewall policies that specify the STRICT_ORDER rule order in the
    stateful engine options settings. Network Firewall evalutes each stateful rule group against a packet starting with
    the group that has the lowest priority setting. You must ensure that the priority settings are unique within each
    policy. For information about You can change the priority settings of your rule groups at any time. To make it
    easier to insert rule groups late"""

    override: Optional[NetworkFirewallStatefulRuleGroupOverride] = Field(default=UNSET, alias="Override")


class StatefulRuleGroupDict(TypedDict):
    rule_group_name: NotRequired[str]
    resource_id: NotRequired[str]
    priority: NotRequired[int]
    override: NotRequired[NetworkFirewallStatefulRuleGroupOverrideDict]
