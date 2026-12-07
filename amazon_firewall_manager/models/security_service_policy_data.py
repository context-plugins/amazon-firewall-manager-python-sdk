from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.type import TypeOrStr
from .policy_option import PolicyOption, PolicyOptionDict


class SecurityServicePolicyData(SdkBaseModel):
    type_: TypeOrStr = Field(alias="Type")
    """The service that the policy is using to protect the resources. This specifies the type of policy that is created,
    either an WAF policy, a Shield Advanced policy, or a security group policy. For security group policies, Firewall
    Manager supports one security group for each common policy and for each content audit policy. This is an adjustable
    limit that you can increase by contacting Amazon Web Services Support."""

    managed_service_data: Optional[str] = Field(default=UNSET, alias="ManagedServiceData")
    r"""Details about the service that are specific to the service type, in JSON format. Example: DNS_FIREWALL
    "{\"type\":\"DNS_FIREWALL\",\"preProcessRuleGroups\":[{\"ruleGroupId\":\"rslvr-frg-1\",\"priority\":10}],\"postProcessRuleGroups\":[{\"ruleGroupId\":\"rslvr-frg-2\",\"priority\":9911}]}"
    Valid values for preProcessRuleGroups are between 1 and 99. Valid values for postProcessRuleGroups are between 9901
    and 10000. Example: IMPORT_NETWORK_FIREWALL
    "{\"type\":\"IMPORT_NETWORK_FIREWALL\",\"awsNetworkFirewallConfig\":{\"networkFirewallStatelessRuleGroupReferences\":[{\"resourceARN\":\"arn:aws:netwo"""

    policy_option: Optional[PolicyOption] = Field(default=UNSET, alias="PolicyOption")


class SecurityServicePolicyDataDict(TypedDict):
    type_: TypeOrStr
    managed_service_data: NotRequired[str]
    policy_option: NotRequired[PolicyOptionDict]
