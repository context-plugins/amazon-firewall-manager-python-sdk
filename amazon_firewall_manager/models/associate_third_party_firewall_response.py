from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.third_party_firewall_status import ThirdPartyFirewallStatusOrStr


class AssociateThirdPartyFirewallResponse(SdkBaseModel):
    third_party_firewall_status: Optional[ThirdPartyFirewallStatusOrStr] = Field(
        default=UNSET, alias="ThirdPartyFirewallStatus"
    )
    """The current status for setting a Firewall Manager policy administrator's account as an administrator of the
    third-party firewall tenant. ONBOARDING - The Firewall Manager policy administrator is being designated as a tenant
    administrator. ONBOARD_COMPLETE - The Firewall Manager policy administrator is designated as a tenant administrator.
    OFFBOARDING - The Firewall Manager policy administrator is being removed as a tenant administrator.
    OFFBOARD_COMPLETE - The Firewall Manager policy administrator has been removed as a tenant administrator. NOT_EXIST
    - The Firewall Manager policy administrator"""


class AssociateThirdPartyFirewallResponseDict(TypedDict):
    third_party_firewall_status: NotRequired[ThirdPartyFirewallStatusOrStr]
