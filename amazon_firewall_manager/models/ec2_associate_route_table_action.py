from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .action_target import ActionTarget, ActionTargetDict


class Ec2AssociateRouteTableAction(SdkBaseModel):
    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A description of the EC2 route table that is associated with the remediation action."""

    route_table_id: ActionTarget = Field(alias="RouteTableId")
    subnet_id: Optional[ActionTarget] = Field(default=UNSET, alias="SubnetId")
    gateway_id: Optional[ActionTarget] = Field(default=UNSET, alias="GatewayId")


class Ec2AssociateRouteTableActionDict(TypedDict):
    description: NotRequired[str]
    route_table_id: ActionTargetDict
    subnet_id: NotRequired[ActionTargetDict]
    gateway_id: NotRequired[ActionTargetDict]
