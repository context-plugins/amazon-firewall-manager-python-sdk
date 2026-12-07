from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .action_target import ActionTarget, ActionTargetDict


class Ec2CreateRouteAction(SdkBaseModel):
    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A description of CreateRoute action in Amazon EC2."""

    destination_cidr_block: Optional[str] = Field(default=UNSET, alias="DestinationCidrBlock")
    """Information about the IPv4 CIDR address block used for the destination match."""

    destination_prefix_list_id: Optional[str] = Field(default=UNSET, alias="DestinationPrefixListId")
    """Information about the ID of a prefix list used for the destination match."""

    destination_ipv6_cidr_block: Optional[str] = Field(default=UNSET, alias="DestinationIpv6CidrBlock")
    """Information about the IPv6 CIDR block destination."""

    vpc_endpoint_id: Optional[ActionTarget] = Field(default=UNSET, alias="VpcEndpointId")
    gateway_id: Optional[ActionTarget] = Field(default=UNSET, alias="GatewayId")
    route_table_id: ActionTarget = Field(alias="RouteTableId")


class Ec2CreateRouteActionDict(TypedDict):
    description: NotRequired[str]
    destination_cidr_block: NotRequired[str]
    destination_prefix_list_id: NotRequired[str]
    destination_ipv6_cidr_block: NotRequired[str]
    vpc_endpoint_id: NotRequired[ActionTargetDict]
    gateway_id: NotRequired[ActionTargetDict]
    route_table_id: ActionTargetDict
