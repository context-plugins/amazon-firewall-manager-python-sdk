from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .route import Route, RouteDict


class NetworkFirewallUnexpectedGatewayRoutesViolation(SdkBaseModel):
    gateway_id: Optional[str] = Field(default=UNSET, alias="GatewayId")
    """Information about the gateway ID."""

    violating_routes: Optional[list[Route]] = Field(default=UNSET, alias="ViolatingRoutes")
    """The routes that are in violation."""

    route_table_id: Optional[str] = Field(default=UNSET, alias="RouteTableId")
    """Information about the route table."""

    vpc_id: Optional[str] = Field(default=UNSET, alias="VpcId")
    """Information about the VPC ID."""


class NetworkFirewallUnexpectedGatewayRoutesViolationDict(TypedDict):
    gateway_id: NotRequired[str]
    violating_routes: NotRequired[list[RouteDict]]
    route_table_id: NotRequired[str]
    vpc_id: NotRequired[str]
