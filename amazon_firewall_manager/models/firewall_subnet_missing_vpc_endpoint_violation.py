from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class FirewallSubnetMissingVpcEndpointViolation(SdkBaseModel):
    firewall_subnet_id: Optional[str] = Field(default=UNSET, alias="FirewallSubnetId")
    """The ID of the firewall that this VPC endpoint is associated with."""

    vpc_id: Optional[str] = Field(default=UNSET, alias="VpcId")
    """The resource ID of the VPC associated with the deleted VPC subnet."""

    subnet_availability_zone: Optional[str] = Field(default=UNSET, alias="SubnetAvailabilityZone")
    """The name of the Availability Zone of the deleted VPC subnet."""

    subnet_availability_zone_id: Optional[str] = Field(default=UNSET, alias="SubnetAvailabilityZoneId")
    """The ID of the Availability Zone of the deleted VPC subnet."""


class FirewallSubnetMissingVpcEndpointViolationDict(TypedDict):
    firewall_subnet_id: NotRequired[str]
    vpc_id: NotRequired[str]
    subnet_availability_zone: NotRequired[str]
    subnet_availability_zone_id: NotRequired[str]
