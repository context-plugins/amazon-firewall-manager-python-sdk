from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DnsDuplicateRuleGroupViolation(SdkBaseModel):
    violation_target: Optional[str] = Field(default=UNSET, alias="ViolationTarget")
    """Information about the VPC ID."""

    violation_target_description: Optional[str] = Field(default=UNSET, alias="ViolationTargetDescription")
    """A description of the violation that specifies the rule group and VPC."""


class DnsDuplicateRuleGroupViolationDict(TypedDict):
    violation_target: NotRequired[str]
    violation_target_description: NotRequired[str]
