from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .possible_remediation_action import PossibleRemediationAction, PossibleRemediationActionDict


class PossibleRemediationActions(SdkBaseModel):
    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A description of the possible remediation actions list."""

    actions: Optional[list[PossibleRemediationAction]] = Field(default=UNSET, alias="Actions")
    """Information about the actions."""


class PossibleRemediationActionsDict(TypedDict):
    description: NotRequired[str]
    actions: NotRequired[list[PossibleRemediationActionDict]]
