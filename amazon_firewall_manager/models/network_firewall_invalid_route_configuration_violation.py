from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .expected_route import ExpectedRoute, ExpectedRouteDict
from .route import Route, RouteDict


class NetworkFirewallInvalidRouteConfigurationViolation(SdkBaseModel):
    affected_subnets: Optional[list[str]] = Field(default=UNSET, alias="AffectedSubnets")
    """The subnets that are affected."""

    route_table_id: Optional[str] = Field(default=UNSET, alias="RouteTableId")
    """The route table ID."""

    is_route_table_used_in_different_az: Optional[bool] = Field(default=UNSET, alias="IsRouteTableUsedInDifferentAZ")
    """Information about whether the route table is used in another Availability Zone."""

    violating_route: Optional[Route] = Field(default=UNSET, alias="ViolatingRoute")
    current_firewall_subnet_route_table: Optional[str] = Field(default=UNSET, alias="CurrentFirewallSubnetRouteTable")
    """The subnet route table for the current firewall."""

    expected_firewall_endpoint: Optional[str] = Field(default=UNSET, alias="ExpectedFirewallEndpoint")
    """The firewall endpoint that's expected."""

    actual_firewall_endpoint: Optional[str] = Field(default=UNSET, alias="ActualFirewallEndpoint")
    """The actual firewall endpoint."""

    expected_firewall_subnet_id: Optional[str] = Field(default=UNSET, alias="ExpectedFirewallSubnetId")
    """The expected subnet ID for the firewall."""

    actual_firewall_subnet_id: Optional[str] = Field(default=UNSET, alias="ActualFirewallSubnetId")
    """The actual subnet ID for the firewall."""

    expected_firewall_subnet_routes: Optional[list[ExpectedRoute]] = Field(
        default=UNSET, alias="ExpectedFirewallSubnetRoutes"
    )
    """The firewall subnet routes that are expected."""

    actual_firewall_subnet_routes: Optional[list[Route]] = Field(default=UNSET, alias="ActualFirewallSubnetRoutes")
    """The actual firewall subnet routes that are expected."""

    internet_gateway_id: Optional[str] = Field(default=UNSET, alias="InternetGatewayId")
    """The internet gateway ID."""

    current_internet_gateway_route_table: Optional[str] = Field(default=UNSET, alias="CurrentInternetGatewayRouteTable")
    """The route table for the current internet gateway."""

    expected_internet_gateway_routes: Optional[list[ExpectedRoute]] = Field(
        default=UNSET, alias="ExpectedInternetGatewayRoutes"
    )
    """The expected routes for the internet gateway."""

    actual_internet_gateway_routes: Optional[list[Route]] = Field(default=UNSET, alias="ActualInternetGatewayRoutes")
    """The actual internet gateway routes."""

    vpc_id: Optional[str] = Field(default=UNSET, alias="VpcId")
    """Information about the VPC ID."""


class NetworkFirewallInvalidRouteConfigurationViolationDict(TypedDict):
    affected_subnets: NotRequired[list[str]]
    route_table_id: NotRequired[str]
    is_route_table_used_in_different_az: NotRequired[bool]
    violating_route: NotRequired[RouteDict]
    current_firewall_subnet_route_table: NotRequired[str]
    expected_firewall_endpoint: NotRequired[str]
    actual_firewall_endpoint: NotRequired[str]
    expected_firewall_subnet_id: NotRequired[str]
    actual_firewall_subnet_id: NotRequired[str]
    expected_firewall_subnet_routes: NotRequired[list[ExpectedRouteDict]]
    actual_firewall_subnet_routes: NotRequired[list[RouteDict]]
    internet_gateway_id: NotRequired[str]
    current_internet_gateway_route_table: NotRequired[str]
    expected_internet_gateway_routes: NotRequired[list[ExpectedRouteDict]]
    actual_internet_gateway_routes: NotRequired[list[RouteDict]]
    vpc_id: NotRequired[str]
