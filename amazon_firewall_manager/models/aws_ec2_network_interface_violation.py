from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AwsEc2NetworkInterfaceViolation(SdkBaseModel):
    violation_target: Optional[str] = Field(default=UNSET, alias="ViolationTarget")
    """The resource ID of the network interface."""

    violating_security_groups: Optional[list[str]] = Field(default=UNSET, alias="ViolatingSecurityGroups")
    """List of security groups that violate the rules specified in the primary security group of the Firewall Manager
    policy."""


class AwsEc2NetworkInterfaceViolationDict(TypedDict):
    violation_target: NotRequired[str]
    violating_security_groups: NotRequired[list[str]]
