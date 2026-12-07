from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.third_party_firewall import ThirdPartyFirewallOrStr


class GetThirdPartyFirewallAssociationStatusRequest(SdkBaseModel):
    third_party_firewall: ThirdPartyFirewallOrStr = Field(alias="ThirdPartyFirewall")
    """The name of the third-party firewall vendor."""


class GetThirdPartyFirewallAssociationStatusRequestDict(TypedDict):
    third_party_firewall: ThirdPartyFirewallOrStr
