from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ThirdPartyFirewallMissingFirewallViolation(SdkBaseModel):
    violation_target: Optional[str] = Field(default=UNSET, alias="ViolationTarget")
    """The ID of the third-party firewall that's causing the violation."""

    vpc: Optional[str] = Field(default=UNSET, alias="VPC")
    """The resource ID of the VPC associated with a third-party firewall."""

    availability_zone: Optional[str] = Field(default=UNSET, alias="AvailabilityZone")
    """The Availability Zone of the third-party firewall that's causing the violation."""

    target_violation_reason: Optional[str] = Field(default=UNSET, alias="TargetViolationReason")
    """The reason the resource is causing this violation, if a reason is available."""


class ThirdPartyFirewallMissingFirewallViolationDict(TypedDict):
    violation_target: NotRequired[str]
    vpc: NotRequired[str]
    availability_zone: NotRequired[str]
    target_violation_reason: NotRequired[str]
