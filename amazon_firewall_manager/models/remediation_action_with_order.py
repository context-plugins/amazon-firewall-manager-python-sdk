from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .remediation_action import RemediationAction, RemediationActionDict


class RemediationActionWithOrder(SdkBaseModel):
    remediation_action: Optional[RemediationAction] = Field(default=UNSET, alias="RemediationAction")
    order: Optional[int] = Field(default=UNSET, alias="Order")
    """The order of the remediation actions in the list."""


class RemediationActionWithOrderDict(TypedDict):
    remediation_action: NotRequired[RemediationActionDict]
    order: NotRequired[int]
