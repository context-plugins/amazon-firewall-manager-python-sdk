from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ThirdPartyFirewallMissingExpectedRouteTableViolation(SdkBaseModel):
    violation_target: Optional[str] = Field(default=UNSET, alias="ViolationTarget")
    """The ID of the third-party firewall or VPC resource that's causing the violation."""

    vpc: Optional[str] = Field(default=UNSET, alias="VPC")
    """The resource ID of the VPC associated with a fireawll subnet that's causing the violation."""

    availability_zone: Optional[str] = Field(default=UNSET, alias="AvailabilityZone")
    """The Availability Zone of the firewall subnet that's causing the violation."""

    current_route_table: Optional[str] = Field(default=UNSET, alias="CurrentRouteTable")
    """The resource ID of the current route table that's associated with the subnet, if one is available."""

    expected_route_table: Optional[str] = Field(default=UNSET, alias="ExpectedRouteTable")
    """The resource ID of the route table that should be associated with the subnet."""


class ThirdPartyFirewallMissingExpectedRouteTableViolationDict(TypedDict):
    violation_target: NotRequired[str]
    vpc: NotRequired[str]
    availability_zone: NotRequired[str]
    current_route_table: NotRequired[str]
    expected_route_table: NotRequired[str]
