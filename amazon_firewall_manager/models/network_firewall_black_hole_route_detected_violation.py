from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .route import Route, RouteDict


class NetworkFirewallBlackHoleRouteDetectedViolation(SdkBaseModel):
    violation_target: Optional[str] = Field(default=UNSET, alias="ViolationTarget")
    """The subnet that has an inactive state."""

    route_table_id: Optional[str] = Field(default=UNSET, alias="RouteTableId")
    """Information about the route table ID."""

    vpc_id: Optional[str] = Field(default=UNSET, alias="VpcId")
    """Information about the VPC ID."""

    violating_routes: Optional[list[Route]] = Field(default=UNSET, alias="ViolatingRoutes")
    """Information about the route or routes that are in violation."""


class NetworkFirewallBlackHoleRouteDetectedViolationDict(TypedDict):
    violation_target: NotRequired[str]
    route_table_id: NotRequired[str]
    vpc_id: NotRequired[str]
    violating_routes: NotRequired[list[RouteDict]]
