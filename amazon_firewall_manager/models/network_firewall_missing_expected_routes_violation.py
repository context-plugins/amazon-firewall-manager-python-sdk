from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .expected_route import ExpectedRoute, ExpectedRouteDict


class NetworkFirewallMissingExpectedRoutesViolation(SdkBaseModel):
    violation_target: Optional[str] = Field(default=UNSET, alias="ViolationTarget")
    """The target of the violation."""

    expected_routes: Optional[list[ExpectedRoute]] = Field(default=UNSET, alias="ExpectedRoutes")
    """The expected routes."""

    vpc_id: Optional[str] = Field(default=UNSET, alias="VpcId")
    """Information about the VPC ID."""


class NetworkFirewallMissingExpectedRoutesViolationDict(TypedDict):
    violation_target: NotRequired[str]
    expected_routes: NotRequired[list[ExpectedRouteDict]]
    vpc_id: NotRequired[str]
