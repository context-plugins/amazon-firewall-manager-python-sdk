from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .action_target import ActionTarget, ActionTargetDict


class Ec2CreateRouteTableAction(SdkBaseModel):
    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A description of the CreateRouteTable action."""

    vpc_id: ActionTarget = Field(alias="VpcId")


class Ec2CreateRouteTableActionDict(TypedDict):
    description: NotRequired[str]
    vpc_id: ActionTargetDict
