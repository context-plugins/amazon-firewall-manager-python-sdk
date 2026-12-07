from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class PartialMatch(SdkBaseModel):
    reference: Optional[str] = Field(default=UNSET, alias="Reference")
    """The reference rule from the primary security group of the Firewall Manager policy."""

    target_violation_reasons: Optional[list[str]] = Field(default=UNSET, alias="TargetViolationReasons")
    """The violation reason."""


class PartialMatchDict(TypedDict):
    reference: NotRequired[str]
    target_violation_reasons: NotRequired[list[str]]
