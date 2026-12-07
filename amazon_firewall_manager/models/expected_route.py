from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ExpectedRoute(SdkBaseModel):
    ip_v4_cidr: Optional[str] = Field(default=UNSET, alias="IpV4Cidr")
    """Information about the IPv4 CIDR block."""

    prefix_list_id: Optional[str] = Field(default=UNSET, alias="PrefixListId")
    """Information about the ID of the prefix list for the route."""

    ip_v6_cidr: Optional[str] = Field(default=UNSET, alias="IpV6Cidr")
    """Information about the IPv6 CIDR block."""

    contributing_subnets: Optional[list[str]] = Field(default=UNSET, alias="ContributingSubnets")
    """Information about the contributing subnets."""

    allowed_targets: Optional[list[str]] = Field(default=UNSET, alias="AllowedTargets")
    """Information about the allowed targets."""

    route_table_id: Optional[str] = Field(default=UNSET, alias="RouteTableId")
    """Information about the route table ID."""


class ExpectedRouteDict(TypedDict):
    ip_v4_cidr: NotRequired[str]
    prefix_list_id: NotRequired[str]
    ip_v6_cidr: NotRequired[str]
    contributing_subnets: NotRequired[list[str]]
    allowed_targets: NotRequired[list[str]]
    route_table_id: NotRequired[str]
