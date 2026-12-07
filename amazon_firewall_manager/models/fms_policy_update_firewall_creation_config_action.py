from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class FmsPolicyUpdateFirewallCreationConfigAction(SdkBaseModel):
    description: Optional[str] = Field(default=UNSET, alias="Description")
    """Describes the remedial action."""

    firewall_creation_config: Optional[str] = Field(default=UNSET, alias="FirewallCreationConfig")
    """A FirewallCreationConfig that you can copy into your current policy's SecurityServiceData in order to remedy
    scope violations."""


class FmsPolicyUpdateFirewallCreationConfigActionDict(TypedDict):
    description: NotRequired[str]
    firewall_creation_config: NotRequired[str]
