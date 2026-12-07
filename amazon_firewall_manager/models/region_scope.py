from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RegionScope(SdkBaseModel):
    regions: Optional[list[str]] = Field(default=UNSET, alias="Regions")
    """The Amazon Web Services Regions that the specified Firewall Manager administrator can perform actions in."""

    all_regions_enabled: Optional[bool] = Field(default=UNSET, alias="AllRegionsEnabled")
    """Allows the specified Firewall Manager administrator to manage all Amazon Web Services Regions."""


class RegionScopeDict(TypedDict):
    regions: NotRequired[list[str]]
    all_regions_enabled: NotRequired[bool]
