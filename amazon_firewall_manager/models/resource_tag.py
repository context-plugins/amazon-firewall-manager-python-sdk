from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ResourceTag(SdkBaseModel):
    key: str = Field(alias="Key")
    """The resource tag key."""

    value: Optional[str] = Field(default=UNSET, alias="Value")
    """The resource tag value. To specify an empty string value, either don't provide this or specify it as ""."""


class ResourceTagDict(TypedDict):
    key: str
    value: NotRequired[str]
