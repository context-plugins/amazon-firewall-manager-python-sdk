from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class NetworkAclIcmpTypeCode(SdkBaseModel):
    code: Optional[int] = Field(default=UNSET, alias="Code")
    """ICMP code."""

    type_: Optional[int] = Field(default=UNSET, alias="Type")
    """ICMP type."""


class NetworkAclIcmpTypeCodeDict(TypedDict):
    code: NotRequired[int]
    type_: NotRequired[int]
