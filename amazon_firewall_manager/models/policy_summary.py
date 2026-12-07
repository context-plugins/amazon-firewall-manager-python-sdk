from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.policy_status import PolicyStatusOrStr
from .enums.security_service_type import SecurityServiceTypeOrStr


class PolicySummary(SdkBaseModel):
    policy_arn: Optional[str] = Field(default=UNSET, alias="PolicyArn")
    """The Amazon Resource Name (ARN) of the specified policy."""

    policy_id: Optional[str] = Field(default=UNSET, alias="PolicyId")
    """The ID of the specified policy."""

    policy_name: Optional[str] = Field(default=UNSET, alias="PolicyName")
    """The name of the specified policy."""

    resource_type: Optional[str] = Field(default=UNSET, alias="ResourceType")
    """The type of resource protected by or in scope of the policy. This is in the format shown in the Amazon Web
    Services Resource Types Reference."""

    security_service_type: Optional[SecurityServiceTypeOrStr] = Field(default=UNSET, alias="SecurityServiceType")
    """The service that the policy is using to protect the resources. This specifies the type of policy that is created,
    either an WAF policy, a Shield Advanced policy, or a security group policy."""

    remediation_enabled: Optional[bool] = Field(default=UNSET, alias="RemediationEnabled")
    """Indicates if the policy should be automatically applied to new resources."""

    delete_unused_fm_managed_resources: Optional[bool] = Field(default=UNSET, alias="DeleteUnusedFMManagedResources")
    """Indicates whether Firewall Manager should automatically remove protections from resources that leave the policy
    scope and clean up resources that Firewall Manager is managing for accounts when those accounts leave policy scope.
    For example, Firewall Manager will disassociate a Firewall Manager managed web ACL from a protected customer
    resource when the customer resource leaves policy scope. By default, Firewall Manager doesn't remove protections or
    delete Firewall Manager managed resources. This option is not available for Shield Advanced or WAF Classic
    policies."""

    policy_status: Optional[PolicyStatusOrStr] = Field(default=UNSET, alias="PolicyStatus")
    """Indicates whether the policy is in or out of an admin's policy or Region scope. ACTIVE - The administrator can
    manage and delete the policy. OUT_OF_ADMIN_SCOPE - The administrator can view the policy, but they can't edit or
    delete the policy. Existing policy protections stay in place. Any new resources that come into scope of the policy
    won't be protected."""


class PolicySummaryDict(TypedDict):
    policy_arn: NotRequired[str]
    policy_id: NotRequired[str]
    policy_name: NotRequired[str]
    resource_type: NotRequired[str]
    security_service_type: NotRequired[SecurityServiceTypeOrStr]
    remediation_enabled: NotRequired[bool]
    delete_unused_fm_managed_resources: NotRequired[bool]
    policy_status: NotRequired[PolicyStatusOrStr]
