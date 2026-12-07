from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .remediation_action_with_order import RemediationActionWithOrder, RemediationActionWithOrderDict


class PossibleRemediationAction(SdkBaseModel):
    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A description of the list of remediation actions."""

    ordered_remediation_actions: list[RemediationActionWithOrder] = Field(alias="OrderedRemediationActions")
    """The ordered list of remediation actions."""

    is_default_action: Optional[bool] = Field(default=UNSET, alias="IsDefaultAction")
    """Information about whether an action is taken by default."""


class PossibleRemediationActionDict(TypedDict):
    description: NotRequired[str]
    ordered_remediation_actions: list[RemediationActionWithOrderDict]
    is_default_action: NotRequired[bool]
