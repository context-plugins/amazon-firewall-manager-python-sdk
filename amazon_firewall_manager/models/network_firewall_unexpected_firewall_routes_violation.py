from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .route import Route, RouteDict


class NetworkFirewallUnexpectedFirewallRoutesViolation(SdkBaseModel):
    firewall_subnet_id: Optional[str] = Field(default=UNSET, alias="FirewallSubnetId")
    """The subnet ID for the firewall."""

    violating_routes: Optional[list[Route]] = Field(default=UNSET, alias="ViolatingRoutes")
    """The routes that are in violation."""

    route_table_id: Optional[str] = Field(default=UNSET, alias="RouteTableId")
    """The ID of the route table."""

    firewall_endpoint: Optional[str] = Field(default=UNSET, alias="FirewallEndpoint")
    """The endpoint of the firewall."""

    vpc_id: Optional[str] = Field(default=UNSET, alias="VpcId")
    """Information about the VPC ID."""


class NetworkFirewallUnexpectedFirewallRoutesViolationDict(TypedDict):
    firewall_subnet_id: NotRequired[str]
    violating_routes: NotRequired[list[RouteDict]]
    route_table_id: NotRequired[str]
    firewall_endpoint: NotRequired[str]
    vpc_id: NotRequired[str]
