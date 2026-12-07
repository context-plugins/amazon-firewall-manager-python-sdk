from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .action_target import ActionTarget, ActionTargetDict


class Ec2ReplaceRouteTableAssociationAction(SdkBaseModel):
    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A description of the ReplaceRouteTableAssociation action in Amazon EC2."""

    association_id: ActionTarget = Field(alias="AssociationId")
    route_table_id: ActionTarget = Field(alias="RouteTableId")


class Ec2ReplaceRouteTableAssociationActionDict(TypedDict):
    description: NotRequired[str]
    association_id: ActionTargetDict
    route_table_id: ActionTargetDict
