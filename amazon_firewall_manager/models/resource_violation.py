from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .aws_ec2_instance_violation import AwsEc2InstanceViolation, AwsEc2InstanceViolationDict
from .aws_ec2_network_interface_violation import AwsEc2NetworkInterfaceViolation, AwsEc2NetworkInterfaceViolationDict
from .aws_vpc_security_group_violation import AwsVpcSecurityGroupViolation, AwsVpcSecurityGroupViolationDict
from .dns_duplicate_rule_group_violation import DnsDuplicateRuleGroupViolation, DnsDuplicateRuleGroupViolationDict
from .dns_rule_group_limit_exceeded_violation import (
    DnsRuleGroupLimitExceededViolation,
    DnsRuleGroupLimitExceededViolationDict,
)
from .dns_rule_group_priority_conflict_violation import (
    DnsRuleGroupPriorityConflictViolation,
    DnsRuleGroupPriorityConflictViolationDict,
)
from .firewall_subnet_is_out_of_scope_violation import (
    FirewallSubnetIsOutOfScopeViolation,
    FirewallSubnetIsOutOfScopeViolationDict,
)
from .firewall_subnet_missing_vpc_endpoint_violation import (
    FirewallSubnetMissingVpcEndpointViolation,
    FirewallSubnetMissingVpcEndpointViolationDict,
)
from .invalid_network_acl_entries_violation import (
    InvalidNetworkAclEntriesViolation,
    InvalidNetworkAclEntriesViolationDict,
)
from .network_firewall_black_hole_route_detected_violation import (
    NetworkFirewallBlackHoleRouteDetectedViolation,
    NetworkFirewallBlackHoleRouteDetectedViolationDict,
)
from .network_firewall_internet_traffic_not_inspected_violation import (
    NetworkFirewallInternetTrafficNotInspectedViolation,
    NetworkFirewallInternetTrafficNotInspectedViolationDict,
)
from .network_firewall_invalid_route_configuration_violation import (
    NetworkFirewallInvalidRouteConfigurationViolation,
    NetworkFirewallInvalidRouteConfigurationViolationDict,
)
from .network_firewall_missing_expected_routes_violation import (
    NetworkFirewallMissingExpectedRoutesViolation,
    NetworkFirewallMissingExpectedRoutesViolationDict,
)
from .network_firewall_missing_expected_rt_violation import (
    NetworkFirewallMissingExpectedRtViolation,
    NetworkFirewallMissingExpectedRtViolationDict,
)
from .network_firewall_missing_firewall_violation import (
    NetworkFirewallMissingFirewallViolation,
    NetworkFirewallMissingFirewallViolationDict,
)
from .network_firewall_missing_subnet_violation import (
    NetworkFirewallMissingSubnetViolation,
    NetworkFirewallMissingSubnetViolationDict,
)
from .network_firewall_policy_modified_violation import (
    NetworkFirewallPolicyModifiedViolation,
    NetworkFirewallPolicyModifiedViolationDict,
)
from .network_firewall_unexpected_firewall_routes_violation import (
    NetworkFirewallUnexpectedFirewallRoutesViolation,
    NetworkFirewallUnexpectedFirewallRoutesViolationDict,
)
from .network_firewall_unexpected_gateway_routes_violation import (
    NetworkFirewallUnexpectedGatewayRoutesViolation,
    NetworkFirewallUnexpectedGatewayRoutesViolationDict,
)
from .possible_remediation_actions import PossibleRemediationActions, PossibleRemediationActionsDict
from .route_has_out_of_scope_endpoint_violation import (
    RouteHasOutOfScopeEndpointViolation,
    RouteHasOutOfScopeEndpointViolationDict,
)
from .third_party_firewall_missing_expected_route_table_violation import (
    ThirdPartyFirewallMissingExpectedRouteTableViolation,
    ThirdPartyFirewallMissingExpectedRouteTableViolationDict,
)
from .third_party_firewall_missing_firewall_violation import (
    ThirdPartyFirewallMissingFirewallViolation,
    ThirdPartyFirewallMissingFirewallViolationDict,
)
from .third_party_firewall_missing_subnet_violation import (
    ThirdPartyFirewallMissingSubnetViolation,
    ThirdPartyFirewallMissingSubnetViolationDict,
)
from .web_acl_has_incompatible_configuration_violation import (
    WebAclHasIncompatibleConfigurationViolation,
    WebAclHasIncompatibleConfigurationViolationDict,
)
from .web_acl_has_out_of_scope_resources_violation import (
    WebAclHasOutOfScopeResourcesViolation,
    WebAclHasOutOfScopeResourcesViolationDict,
)


class ResourceViolation(SdkBaseModel):
    aws_vpc_security_group_violation: Optional[AwsVpcSecurityGroupViolation] = Field(
        default=UNSET, alias="AwsVPCSecurityGroupViolation"
    )
    aws_ec2_network_interface_violation: Optional[AwsEc2NetworkInterfaceViolation] = Field(
        default=UNSET, alias="AwsEc2NetworkInterfaceViolation"
    )
    aws_ec2_instance_violation: Optional[AwsEc2InstanceViolation] = Field(
        default=UNSET, alias="AwsEc2InstanceViolation"
    )
    network_firewall_missing_firewall_violation: Optional[NetworkFirewallMissingFirewallViolation] = Field(
        default=UNSET, alias="NetworkFirewallMissingFirewallViolation"
    )
    network_firewall_missing_subnet_violation: Optional[NetworkFirewallMissingSubnetViolation] = Field(
        default=UNSET, alias="NetworkFirewallMissingSubnetViolation"
    )
    network_firewall_missing_expected_rt_violation: Optional[NetworkFirewallMissingExpectedRtViolation] = Field(
        default=UNSET, alias="NetworkFirewallMissingExpectedRTViolation"
    )
    network_firewall_policy_modified_violation: Optional[NetworkFirewallPolicyModifiedViolation] = Field(
        default=UNSET, alias="NetworkFirewallPolicyModifiedViolation"
    )
    network_firewall_internet_traffic_not_inspected_violation: Optional[
        NetworkFirewallInternetTrafficNotInspectedViolation
    ] = Field(default=UNSET, alias="NetworkFirewallInternetTrafficNotInspectedViolation")
    network_firewall_invalid_route_configuration_violation: Optional[
        NetworkFirewallInvalidRouteConfigurationViolation
    ] = Field(default=UNSET, alias="NetworkFirewallInvalidRouteConfigurationViolation")
    network_firewall_black_hole_route_detected_violation: Optional[
        NetworkFirewallBlackHoleRouteDetectedViolation
    ] = Field(default=UNSET, alias="NetworkFirewallBlackHoleRouteDetectedViolation")
    network_firewall_unexpected_firewall_routes_violation: Optional[
        NetworkFirewallUnexpectedFirewallRoutesViolation
    ] = Field(default=UNSET, alias="NetworkFirewallUnexpectedFirewallRoutesViolation")
    network_firewall_unexpected_gateway_routes_violation: Optional[
        NetworkFirewallUnexpectedGatewayRoutesViolation
    ] = Field(default=UNSET, alias="NetworkFirewallUnexpectedGatewayRoutesViolation")
    network_firewall_missing_expected_routes_violation: Optional[NetworkFirewallMissingExpectedRoutesViolation] = Field(
        default=UNSET, alias="NetworkFirewallMissingExpectedRoutesViolation"
    )
    dns_rule_group_priority_conflict_violation: Optional[DnsRuleGroupPriorityConflictViolation] = Field(
        default=UNSET, alias="DnsRuleGroupPriorityConflictViolation"
    )
    dns_duplicate_rule_group_violation: Optional[DnsDuplicateRuleGroupViolation] = Field(
        default=UNSET, alias="DnsDuplicateRuleGroupViolation"
    )
    dns_rule_group_limit_exceeded_violation: Optional[DnsRuleGroupLimitExceededViolation] = Field(
        default=UNSET, alias="DnsRuleGroupLimitExceededViolation"
    )
    firewall_subnet_is_out_of_scope_violation: Optional[FirewallSubnetIsOutOfScopeViolation] = Field(
        default=UNSET, alias="FirewallSubnetIsOutOfScopeViolation"
    )
    route_has_out_of_scope_endpoint_violation: Optional[RouteHasOutOfScopeEndpointViolation] = Field(
        default=UNSET, alias="RouteHasOutOfScopeEndpointViolation"
    )
    third_party_firewall_missing_firewall_violation: Optional[ThirdPartyFirewallMissingFirewallViolation] = Field(
        default=UNSET, alias="ThirdPartyFirewallMissingFirewallViolation"
    )
    third_party_firewall_missing_subnet_violation: Optional[ThirdPartyFirewallMissingSubnetViolation] = Field(
        default=UNSET, alias="ThirdPartyFirewallMissingSubnetViolation"
    )
    third_party_firewall_missing_expected_route_table_violation: Optional[
        ThirdPartyFirewallMissingExpectedRouteTableViolation
    ] = Field(default=UNSET, alias="ThirdPartyFirewallMissingExpectedRouteTableViolation")
    firewall_subnet_missing_vpc_endpoint_violation: Optional[FirewallSubnetMissingVpcEndpointViolation] = Field(
        default=UNSET, alias="FirewallSubnetMissingVPCEndpointViolation"
    )
    invalid_network_acl_entries_violation: Optional[InvalidNetworkAclEntriesViolation] = Field(
        default=UNSET, alias="InvalidNetworkAclEntriesViolation"
    )
    possible_remediation_actions: Optional[PossibleRemediationActions] = Field(
        default=UNSET, alias="PossibleRemediationActions"
    )
    web_acl_has_incompatible_configuration_violation: Optional[WebAclHasIncompatibleConfigurationViolation] = Field(
        default=UNSET, alias="WebACLHasIncompatibleConfigurationViolation"
    )
    web_acl_has_out_of_scope_resources_violation: Optional[WebAclHasOutOfScopeResourcesViolation] = Field(
        default=UNSET, alias="WebACLHasOutOfScopeResourcesViolation"
    )


class ResourceViolationDict(TypedDict):
    aws_vpc_security_group_violation: NotRequired[AwsVpcSecurityGroupViolationDict]
    aws_ec2_network_interface_violation: NotRequired[AwsEc2NetworkInterfaceViolationDict]
    aws_ec2_instance_violation: NotRequired[AwsEc2InstanceViolationDict]
    network_firewall_missing_firewall_violation: NotRequired[NetworkFirewallMissingFirewallViolationDict]
    network_firewall_missing_subnet_violation: NotRequired[NetworkFirewallMissingSubnetViolationDict]
    network_firewall_missing_expected_rt_violation: NotRequired[NetworkFirewallMissingExpectedRtViolationDict]
    network_firewall_policy_modified_violation: NotRequired[NetworkFirewallPolicyModifiedViolationDict]
    network_firewall_internet_traffic_not_inspected_violation: NotRequired[
        NetworkFirewallInternetTrafficNotInspectedViolationDict
    ]
    network_firewall_invalid_route_configuration_violation: NotRequired[
        NetworkFirewallInvalidRouteConfigurationViolationDict
    ]
    network_firewall_black_hole_route_detected_violation: NotRequired[
        NetworkFirewallBlackHoleRouteDetectedViolationDict
    ]
    network_firewall_unexpected_firewall_routes_violation: NotRequired[
        NetworkFirewallUnexpectedFirewallRoutesViolationDict
    ]
    network_firewall_unexpected_gateway_routes_violation: NotRequired[
        NetworkFirewallUnexpectedGatewayRoutesViolationDict
    ]
    network_firewall_missing_expected_routes_violation: NotRequired[NetworkFirewallMissingExpectedRoutesViolationDict]
    dns_rule_group_priority_conflict_violation: NotRequired[DnsRuleGroupPriorityConflictViolationDict]
    dns_duplicate_rule_group_violation: NotRequired[DnsDuplicateRuleGroupViolationDict]
    dns_rule_group_limit_exceeded_violation: NotRequired[DnsRuleGroupLimitExceededViolationDict]
    firewall_subnet_is_out_of_scope_violation: NotRequired[FirewallSubnetIsOutOfScopeViolationDict]
    route_has_out_of_scope_endpoint_violation: NotRequired[RouteHasOutOfScopeEndpointViolationDict]
    third_party_firewall_missing_firewall_violation: NotRequired[ThirdPartyFirewallMissingFirewallViolationDict]
    third_party_firewall_missing_subnet_violation: NotRequired[ThirdPartyFirewallMissingSubnetViolationDict]
    third_party_firewall_missing_expected_route_table_violation: NotRequired[
        ThirdPartyFirewallMissingExpectedRouteTableViolationDict
    ]
    firewall_subnet_missing_vpc_endpoint_violation: NotRequired[FirewallSubnetMissingVpcEndpointViolationDict]
    invalid_network_acl_entries_violation: NotRequired[InvalidNetworkAclEntriesViolationDict]
    possible_remediation_actions: NotRequired[PossibleRemediationActionsDict]
    web_acl_has_incompatible_configuration_violation: NotRequired[WebAclHasIncompatibleConfigurationViolationDict]
    web_acl_has_out_of_scope_resources_violation: NotRequired[WebAclHasOutOfScopeResourcesViolationDict]
