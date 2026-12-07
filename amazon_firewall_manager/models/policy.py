from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.policy_status import PolicyStatusOrStr
from .enums.resource_tag_logical_operator import ResourceTagLogicalOperatorOrStr
from .resource_tag import ResourceTag, ResourceTagDict
from .security_service_policy_data import SecurityServicePolicyData, SecurityServicePolicyDataDict


class Policy(SdkBaseModel):
    policy_id: Optional[str] = Field(default=UNSET, alias="PolicyId")
    """The ID of the Firewall Manager policy."""

    policy_name: str = Field(alias="PolicyName")
    """The name of the Firewall Manager policy."""

    policy_update_token: Optional[str] = Field(default=UNSET, alias="PolicyUpdateToken")
    """A unique identifier for each update to the policy. When issuing a PutPolicy request, the PolicyUpdateToken in the
    request must match the PolicyUpdateToken of the current policy version. To get the PolicyUpdateToken of the current
    policy version, use a GetPolicy request."""

    security_service_policy_data: SecurityServicePolicyData = Field(alias="SecurityServicePolicyData")
    resource_type: str = Field(alias="ResourceType")
    """The type of resource protected by or in scope of the policy. This is in the format shown in the Amazon Web
    Services Resource Types Reference. To apply this policy to multiple resource types, specify a resource type of
    ResourceTypeList and then specify the resource types in a ResourceTypeList. The following are valid resource types
    for each Firewall Manager policy type: Amazon Web Services WAF Classic - AWS::ApiGateway::Stage,
    AWS::CloudFront::Distribution, and AWS::ElasticLoadBalancingV2::LoadBalancer. WAF - AWS::ApiGateway::Stage,
    AWS::ElasticLoadBalancingV2::LoadBalancer, and AWS::CloudFront"""

    resource_type_list: Optional[list[str]] = Field(default=UNSET, alias="ResourceTypeList")
    """An array of ResourceType objects. Use this only to specify multiple resource types. To specify a single resource
    type, use ResourceType."""

    resource_tags: Optional[list[ResourceTag]] = Field(default=UNSET, alias="ResourceTags")
    """An array of ResourceTag objects."""

    exclude_resource_tags: bool = Field(alias="ExcludeResourceTags")
    """If set to True, resources with the tags that are specified in the ResourceTag array are not in scope of the
    policy. If set to False, and the ResourceTag array is not null, only resources with the specified tags are in scope
    of the policy."""

    remediation_enabled: bool = Field(alias="RemediationEnabled")
    """Indicates if the policy should be automatically applied to new resources."""

    delete_unused_fm_managed_resources: Optional[bool] = Field(default=UNSET, alias="DeleteUnusedFMManagedResources")
    """Indicates whether Firewall Manager should automatically remove protections from resources that leave the policy
    scope and clean up resources that Firewall Manager is managing for accounts when those accounts leave policy scope.
    For example, Firewall Manager will disassociate a Firewall Manager managed web ACL from a protected customer
    resource when the customer resource leaves policy scope. By default, Firewall Manager doesn't remove protections or
    delete Firewall Manager managed resources. This option is not available for Shield Advanced or WAF Classic
    policies."""

    include_map: Optional[dict[str, Any]] = Field(default=UNSET, alias="IncludeMap")
    """Specifies the Amazon Web Services account IDs and Organizations organizational units (OUs) to include in the
    policy. Specifying an OU is the equivalent of specifying all accounts in the OU and in any of its child OUs,
    including any child OUs and accounts that are added at a later time. You can specify inclusions or exclusions, but
    not both. If you specify an IncludeMap, Firewall Manager applies the policy to all accounts specified by the
    IncludeMap, and does not evaluate any ExcludeMap specifications. If you do not specify an IncludeMap, then Firewall
    Manager applies the policy to all accounts"""

    exclude_map: Optional[dict[str, Any]] = Field(default=UNSET, alias="ExcludeMap")
    """Specifies the Amazon Web Services account IDs and Organizations organizational units (OUs) to exclude from the
    policy. Specifying an OU is the equivalent of specifying all accounts in the OU and in any of its child OUs,
    including any child OUs and accounts that are added at a later time. You can specify inclusions or exclusions, but
    not both. If you specify an IncludeMap, Firewall Manager applies the policy to all accounts specified by the
    IncludeMap, and does not evaluate any ExcludeMap specifications. If you do not specify an IncludeMap, then Firewall
    Manager applies the policy to all accoun"""

    resource_set_ids: Optional[list[str]] = Field(default=UNSET, alias="ResourceSetIds")
    """The unique identifiers of the resource sets used by the policy."""

    policy_description: Optional[str] = Field(default=UNSET, alias="PolicyDescription")
    """Your description of the Firewall Manager policy."""

    policy_status: Optional[PolicyStatusOrStr] = Field(default=UNSET, alias="PolicyStatus")
    """Indicates whether the policy is in or out of an admin's policy or Region scope. ACTIVE - The administrator can
    manage and delete the policy. OUT_OF_ADMIN_SCOPE - The administrator can view the policy, but they can't edit or
    delete the policy. Existing policy protections stay in place. Any new resources that come into scope of the policy
    won't be protected."""

    resource_tag_logical_operator: Optional[ResourceTagLogicalOperatorOrStr] = Field(
        default=UNSET, alias="ResourceTagLogicalOperator"
    )
    """Specifies whether to combine multiple resource tags with AND, so that a resource must have all tags to be
    included or excluded, or OR, so that a resource must have at least one tag. Default: AND"""


class PolicyDict(TypedDict):
    policy_id: NotRequired[str]
    policy_name: str
    policy_update_token: NotRequired[str]
    security_service_policy_data: SecurityServicePolicyDataDict
    resource_type: str
    resource_type_list: NotRequired[list[str]]
    resource_tags: NotRequired[list[ResourceTagDict]]
    exclude_resource_tags: bool
    remediation_enabled: bool
    delete_unused_fm_managed_resources: NotRequired[bool]
    include_map: NotRequired[dict[str, Any]]
    exclude_map: NotRequired[dict[str, Any]]
    resource_set_ids: NotRequired[list[str]]
    policy_description: NotRequired[str]
    policy_status: NotRequired[PolicyStatusOrStr]
    resource_tag_logical_operator: NotRequired[ResourceTagLogicalOperatorOrStr]
