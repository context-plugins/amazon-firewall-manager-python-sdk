from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.reason import ReasonOrStr


class FailedItem(SdkBaseModel):
    uri: Optional[str] = Field(default=UNSET, alias="URI")
    """The univeral resource indicator (URI) of the resource that failed."""

    reason: Optional[ReasonOrStr] = Field(default=UNSET, alias="Reason")
    """The reason the resource's association could not be updated."""


class FailedItemDict(TypedDict):
    uri: NotRequired[str]
    reason: NotRequired[ReasonOrStr]
