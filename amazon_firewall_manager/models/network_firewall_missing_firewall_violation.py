from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class NetworkFirewallMissingFirewallViolation(SdkBaseModel):
    violation_target: Optional[str] = Field(default=UNSET, alias="ViolationTarget")
    """The ID of the Network Firewall or VPC resource that's in violation."""

    vpc: Optional[str] = Field(default=UNSET, alias="VPC")
    """The resource ID of the VPC associated with a violating subnet."""

    availability_zone: Optional[str] = Field(default=UNSET, alias="AvailabilityZone")
    """The Availability Zone of a violating subnet."""

    target_violation_reason: Optional[str] = Field(default=UNSET, alias="TargetViolationReason")
    """The reason the resource has this violation, if one is available."""


class NetworkFirewallMissingFirewallViolationDict(TypedDict):
    violation_target: NotRequired[str]
    vpc: NotRequired[str]
    availability_zone: NotRequired[str]
    target_violation_reason: NotRequired[str]
