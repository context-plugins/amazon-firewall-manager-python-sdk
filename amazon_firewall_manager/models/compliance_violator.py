from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.violation_reason import ViolationReasonOrStr


class ComplianceViolator(SdkBaseModel):
    resource_id: Optional[str] = Field(default=UNSET, alias="ResourceId")
    """The resource ID."""

    violation_reason: Optional[ViolationReasonOrStr] = Field(default=UNSET, alias="ViolationReason")
    """The reason that the resource is not protected by the policy."""

    resource_type: Optional[str] = Field(default=UNSET, alias="ResourceType")
    """The resource type. This is in the format shown in the Amazon Web Services Resource Types Reference. For example:
    AWS::ElasticLoadBalancingV2::LoadBalancer, AWS::CloudFront::Distribution, or
    AWS::NetworkFirewall::FirewallPolicy."""

    metadata: Optional[dict[str, str]] = Field(default=UNSET, alias="Metadata")
    """Metadata about the resource that doesn't comply with the policy scope."""


class ComplianceViolatorDict(TypedDict):
    resource_id: NotRequired[str]
    violation_reason: NotRequired[ViolationReasonOrStr]
    resource_type: NotRequired[str]
    metadata: NotRequired[dict[str, str]]
