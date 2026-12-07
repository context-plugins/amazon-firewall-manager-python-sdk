from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .aws_ec2_network_interface_violation import AwsEc2NetworkInterfaceViolation, AwsEc2NetworkInterfaceViolationDict


class AwsEc2InstanceViolation(SdkBaseModel):
    violation_target: Optional[str] = Field(default=UNSET, alias="ViolationTarget")
    """The resource ID of the EC2 instance."""

    aws_ec2_network_interface_violations: Optional[list[AwsEc2NetworkInterfaceViolation]] = Field(
        default=UNSET, alias="AwsEc2NetworkInterfaceViolations"
    )
    """Violation detail for network interfaces associated with the EC2 instance."""


class AwsEc2InstanceViolationDict(TypedDict):
    violation_target: NotRequired[str]
    aws_ec2_network_interface_violations: NotRequired[list[AwsEc2NetworkInterfaceViolationDict]]
