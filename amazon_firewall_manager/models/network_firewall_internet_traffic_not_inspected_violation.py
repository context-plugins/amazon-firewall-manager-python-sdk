from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .expected_route import ExpectedRoute, ExpectedRouteDict
from .route import Route, RouteDict


class NetworkFirewallInternetTrafficNotInspectedViolation(SdkBaseModel):
    subnet_id: Optional[str] = Field(default=UNSET, alias="SubnetId")
    """The subnet ID."""

    subnet_availability_zone: Optional[str] = Field(default=UNSET, alias="SubnetAvailabilityZone")
    """The subnet Availability Zone."""

    route_table_id: Optional[str] = Field(default=UNSET, alias="RouteTableId")
    """Information about the route table ID."""

    violating_routes: Optional[list[Route]] = Field(default=UNSET, alias="ViolatingRoutes")
    """The route or routes that are in violation."""

    is_route_table_used_in_different_az: Optional[bool] = Field(default=UNSET, alias="IsRouteTableUsedInDifferentAZ")
    """Information about whether the route table is used in another Availability Zone."""

    current_firewall_subnet_route_table: Optional[str] = Field(default=UNSET, alias="CurrentFirewallSubnetRouteTable")
    """Information about the subnet route table for the current firewall."""

    expected_firewall_endpoint: Optional[str] = Field(default=UNSET, alias="ExpectedFirewallEndpoint")
    """The expected endpoint for the current firewall."""

    firewall_subnet_id: Optional[str] = Field(default=UNSET, alias="FirewallSubnetId")
    """The firewall subnet ID."""

    expected_firewall_subnet_routes: Optional[list[ExpectedRoute]] = Field(
        default=UNSET, alias="ExpectedFirewallSubnetRoutes"
    )
    """The firewall subnet routes that are expected."""

    actual_firewall_subnet_routes: Optional[list[Route]] = Field(default=UNSET, alias="ActualFirewallSubnetRoutes")
    """The actual firewall subnet routes."""

    internet_gateway_id: Optional[str] = Field(default=UNSET, alias="InternetGatewayId")
    """The internet gateway ID."""

    current_internet_gateway_route_table: Optional[str] = Field(default=UNSET, alias="CurrentInternetGatewayRouteTable")
    """The current route table for the internet gateway."""

    expected_internet_gateway_routes: Optional[list[ExpectedRoute]] = Field(
        default=UNSET, alias="ExpectedInternetGatewayRoutes"
    )
    """The internet gateway routes that are expected."""

    actual_internet_gateway_routes: Optional[list[Route]] = Field(default=UNSET, alias="ActualInternetGatewayRoutes")
    """The actual internet gateway routes."""

    vpc_id: Optional[str] = Field(default=UNSET, alias="VpcId")
    """Information about the VPC ID."""


class NetworkFirewallInternetTrafficNotInspectedViolationDict(TypedDict):
    subnet_id: NotRequired[str]
    subnet_availability_zone: NotRequired[str]
    route_table_id: NotRequired[str]
    violating_routes: NotRequired[list[RouteDict]]
    is_route_table_used_in_different_az: NotRequired[bool]
    current_firewall_subnet_route_table: NotRequired[str]
    expected_firewall_endpoint: NotRequired[str]
    firewall_subnet_id: NotRequired[str]
    expected_firewall_subnet_routes: NotRequired[list[ExpectedRouteDict]]
    actual_firewall_subnet_routes: NotRequired[list[RouteDict]]
    internet_gateway_id: NotRequired[str]
    current_internet_gateway_route_table: NotRequired[str]
    expected_internet_gateway_routes: NotRequired[list[ExpectedRouteDict]]
    actual_internet_gateway_routes: NotRequired[list[RouteDict]]
    vpc_id: NotRequired[str]
