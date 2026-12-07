from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .action_target import ActionTarget, ActionTargetDict


class Ec2CopyRouteTableAction(SdkBaseModel):
    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A description of the copied EC2 route table that is associated with the remediation action."""

    vpc_id: ActionTarget = Field(alias="VpcId")
    route_table_id: ActionTarget = Field(alias="RouteTableId")


class Ec2CopyRouteTableActionDict(TypedDict):
    description: NotRequired[str]
    vpc_id: ActionTargetDict
    route_table_id: ActionTargetDict
