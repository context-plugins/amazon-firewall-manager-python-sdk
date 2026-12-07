from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionTarget(SdkBaseModel):
    resource_id: Optional[str] = Field(default=UNSET, alias="ResourceId")
    """The ID of the remediation target."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A description of the remediation action target."""


class ActionTargetDict(TypedDict):
    resource_id: NotRequired[str]
    description: NotRequired[str]
