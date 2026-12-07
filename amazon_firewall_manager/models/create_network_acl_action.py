from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .action_target import ActionTarget, ActionTargetDict


class CreateNetworkAclAction(SdkBaseModel):
    description: Optional[str] = Field(default=UNSET, alias="Description")
    """Brief description of this remediation action."""

    vpc: Optional[ActionTarget] = Field(default=UNSET, alias="Vpc")
    fms_can_remediate: Optional[bool] = Field(default=UNSET, alias="FMSCanRemediate")
    """Indicates whether it is possible for Firewall Manager to perform this remediation action. A false value indicates
    that auto remediation is disabled or Firewall Manager is unable to perform the action due to a conflict of some
    kind."""


class CreateNetworkAclActionDict(TypedDict):
    description: NotRequired[str]
    vpc: NotRequired[ActionTargetDict]
    fms_can_remediate: NotRequired[bool]
