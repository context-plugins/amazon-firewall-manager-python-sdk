from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class FirewallSubnetIsOutOfScopeViolation(SdkBaseModel):
    firewall_subnet_id: Optional[str] = Field(default=UNSET, alias="FirewallSubnetId")
    """The ID of the firewall subnet that violates the policy scope."""

    vpc_id: Optional[str] = Field(default=UNSET, alias="VpcId")
    """The VPC ID of the firewall subnet that violates the policy scope."""

    subnet_availability_zone: Optional[str] = Field(default=UNSET, alias="SubnetAvailabilityZone")
    """The Availability Zone of the firewall subnet that violates the policy scope."""

    subnet_availability_zone_id: Optional[str] = Field(default=UNSET, alias="SubnetAvailabilityZoneId")
    """The Availability Zone ID of the firewall subnet that violates the policy scope."""

    vpc_endpoint_id: Optional[str] = Field(default=UNSET, alias="VpcEndpointId")
    """The VPC endpoint ID of the firewall subnet that violates the policy scope."""


class FirewallSubnetIsOutOfScopeViolationDict(TypedDict):
    firewall_subnet_id: NotRequired[str]
    vpc_id: NotRequired[str]
    subnet_availability_zone: NotRequired[str]
    subnet_availability_zone_id: NotRequired[str]
    vpc_endpoint_id: NotRequired[str]
