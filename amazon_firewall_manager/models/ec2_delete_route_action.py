from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .action_target import ActionTarget, ActionTargetDict


class Ec2DeleteRouteAction(SdkBaseModel):
    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A description of the DeleteRoute action."""

    destination_cidr_block: Optional[str] = Field(default=UNSET, alias="DestinationCidrBlock")
    """Information about the IPv4 CIDR range for the route. The value you specify must match the CIDR for the route
    exactly."""

    destination_prefix_list_id: Optional[str] = Field(default=UNSET, alias="DestinationPrefixListId")
    """Information about the ID of the prefix list for the route."""

    destination_ipv6_cidr_block: Optional[str] = Field(default=UNSET, alias="DestinationIpv6CidrBlock")
    """Information about the IPv6 CIDR range for the route. The value you specify must match the CIDR for the route
    exactly."""

    route_table_id: ActionTarget = Field(alias="RouteTableId")


class Ec2DeleteRouteActionDict(TypedDict):
    description: NotRequired[str]
    destination_cidr_block: NotRequired[str]
    destination_prefix_list_id: NotRequired[str]
    destination_ipv6_cidr_block: NotRequired[str]
    route_table_id: ActionTargetDict
