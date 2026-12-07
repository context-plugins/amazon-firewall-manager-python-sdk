from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.third_party_firewall_status_disassociate_third_party_firewall_response import (
    ThirdPartyFirewallStatusDisassociateThirdPartyFirewallResponseOrStr,
)


class DisassociateThirdPartyFirewallResponse(SdkBaseModel):
    third_party_firewall_status: Optional[ThirdPartyFirewallStatusDisassociateThirdPartyFirewallResponseOrStr] = Field(
        default=UNSET, alias="ThirdPartyFirewallStatus"
    )
    """The current status for the disassociation of a Firewall Manager administrators account with a third-party
    firewall."""


class DisassociateThirdPartyFirewallResponseDict(TypedDict):
    third_party_firewall_status: NotRequired[ThirdPartyFirewallStatusDisassociateThirdPartyFirewallResponseOrStr]
