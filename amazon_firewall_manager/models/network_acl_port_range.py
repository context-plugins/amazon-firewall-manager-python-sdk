from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class NetworkAclPortRange(SdkBaseModel):
    from_: Optional[int] = Field(default=UNSET, alias="From")
    """The beginning port number of the range."""

    to: Optional[int] = Field(default=UNSET, alias="To")
    """The ending port number of the range."""


class NetworkAclPortRangeDict(TypedDict):
    from_: NotRequired[int]
    to: NotRequired[int]
