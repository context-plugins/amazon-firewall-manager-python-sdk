from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .route import Route, RouteDict


class RouteHasOutOfScopeEndpointViolation(SdkBaseModel):
    subnet_id: Optional[str] = Field(default=UNSET, alias="SubnetId")
    """The ID of the subnet associated with the route that violates the policy scope."""

    vpc_id: Optional[str] = Field(default=UNSET, alias="VpcId")
    """The VPC ID of the route that violates the policy scope."""

    route_table_id: Optional[str] = Field(default=UNSET, alias="RouteTableId")
    """The ID of the route table."""

    violating_routes: Optional[list[Route]] = Field(default=UNSET, alias="ViolatingRoutes")
    """The list of routes that violate the route table."""

    subnet_availability_zone: Optional[str] = Field(default=UNSET, alias="SubnetAvailabilityZone")
    """The subnet's Availability Zone."""

    subnet_availability_zone_id: Optional[str] = Field(default=UNSET, alias="SubnetAvailabilityZoneId")
    """The ID of the subnet's Availability Zone."""

    current_firewall_subnet_route_table: Optional[str] = Field(default=UNSET, alias="CurrentFirewallSubnetRouteTable")
    """The route table associated with the current firewall subnet."""

    firewall_subnet_id: Optional[str] = Field(default=UNSET, alias="FirewallSubnetId")
    """The ID of the firewall subnet."""

    firewall_subnet_routes: Optional[list[Route]] = Field(default=UNSET, alias="FirewallSubnetRoutes")
    """The list of firewall subnet routes."""

    internet_gateway_id: Optional[str] = Field(default=UNSET, alias="InternetGatewayId")
    """The ID of the Internet Gateway."""

    current_internet_gateway_route_table: Optional[str] = Field(default=UNSET, alias="CurrentInternetGatewayRouteTable")
    """The current route table associated with the Internet Gateway."""

    internet_gateway_routes: Optional[list[Route]] = Field(default=UNSET, alias="InternetGatewayRoutes")
    """The routes in the route table associated with the Internet Gateway."""


class RouteHasOutOfScopeEndpointViolationDict(TypedDict):
    subnet_id: NotRequired[str]
    vpc_id: NotRequired[str]
    route_table_id: NotRequired[str]
    violating_routes: NotRequired[list[RouteDict]]
    subnet_availability_zone: NotRequired[str]
    subnet_availability_zone_id: NotRequired[str]
    current_firewall_subnet_route_table: NotRequired[str]
    firewall_subnet_id: NotRequired[str]
    firewall_subnet_routes: NotRequired[list[RouteDict]]
    internet_gateway_id: NotRequired[str]
    current_internet_gateway_route_table: NotRequired[str]
    internet_gateway_routes: NotRequired[list[RouteDict]]
