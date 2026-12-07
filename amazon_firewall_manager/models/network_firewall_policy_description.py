from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .stateful_engine_options import StatefulEngineOptions, StatefulEngineOptionsDict
from .stateful_rule_group import StatefulRuleGroup, StatefulRuleGroupDict
from .stateless_rule_group import StatelessRuleGroup, StatelessRuleGroupDict


class NetworkFirewallPolicyDescription(SdkBaseModel):
    stateless_rule_groups: Optional[list[StatelessRuleGroup]] = Field(default=UNSET, alias="StatelessRuleGroups")
    """The stateless rule groups that are used in the Network Firewall firewall policy."""

    stateless_default_actions: Optional[list[str]] = Field(default=UNSET, alias="StatelessDefaultActions")
    """The actions to take on packets that don't match any of the stateless rule groups."""

    stateless_fragment_default_actions: Optional[list[str]] = Field(
        default=UNSET, alias="StatelessFragmentDefaultActions"
    )
    """The actions to take on packet fragments that don't match any of the stateless rule groups."""

    stateless_custom_actions: Optional[list[str]] = Field(default=UNSET, alias="StatelessCustomActions")
    """Names of custom actions that are available for use in the stateless default actions settings."""

    stateful_rule_groups: Optional[list[StatefulRuleGroup]] = Field(default=UNSET, alias="StatefulRuleGroups")
    """The stateful rule groups that are used in the Network Firewall firewall policy."""

    stateful_default_actions: Optional[list[str]] = Field(default=UNSET, alias="StatefulDefaultActions")
    """The default actions to take on a packet that doesn't match any stateful rules. The stateful default action is
    optional, and is only valid when using the strict rule order. Valid values of the stateful default action:
    aws:drop_strict aws:drop_established aws:alert_strict aws:alert_established"""

    stateful_engine_options: Optional[StatefulEngineOptions] = Field(default=UNSET, alias="StatefulEngineOptions")


class NetworkFirewallPolicyDescriptionDict(TypedDict):
    stateless_rule_groups: NotRequired[list[StatelessRuleGroupDict]]
    stateless_default_actions: NotRequired[list[str]]
    stateless_fragment_default_actions: NotRequired[list[str]]
    stateless_custom_actions: NotRequired[list[str]]
    stateful_rule_groups: NotRequired[list[StatefulRuleGroupDict]]
    stateful_default_actions: NotRequired[list[str]]
    stateful_engine_options: NotRequired[StatefulEngineOptionsDict]
