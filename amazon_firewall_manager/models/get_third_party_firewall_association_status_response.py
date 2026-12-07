from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.marketplace_onboarding_status import MarketplaceOnboardingStatusOrStr
from .enums.third_party_firewall_status_get_third_party_firewall_association_status_response import (
    ThirdPartyFirewallStatusGetThirdPartyFirewallAssociationStatusResponseOrStr,
)


class GetThirdPartyFirewallAssociationStatusResponse(SdkBaseModel):
    third_party_firewall_status: Optional[
        ThirdPartyFirewallStatusGetThirdPartyFirewallAssociationStatusResponseOrStr
    ] = Field(default=UNSET, alias="ThirdPartyFirewallStatus")
    """The current status for setting a Firewall Manager policy administrators account as an administrator of the
    third-party firewall tenant. ONBOARDING - The Firewall Manager policy administrator is being designated as a tenant
    administrator. ONBOARD_COMPLETE - The Firewall Manager policy administrator is designated as a tenant administrator.
    OFFBOARDING - The Firewall Manager policy administrator is being removed as a tenant administrator.
    OFFBOARD_COMPLETE - The Firewall Manager policy administrator has been removed as a tenant administrator. NOT_EXIST
    - The Firewall Manager policy administrator"""

    marketplace_onboarding_status: Optional[MarketplaceOnboardingStatusOrStr] = Field(
        default=UNSET, alias="MarketplaceOnboardingStatus"
    )
    """The status for subscribing to the third-party firewall vendor in the Amazon Web Services Marketplace.
    NO_SUBSCRIPTION - The Firewall Manager policy administrator isn't subscribed to the third-party firewall service in
    the Amazon Web Services Marketplace. NOT_COMPLETE - The Firewall Manager policy administrator is in the process of
    subscribing to the third-party firewall service in the Amazon Web Services Marketplace, but doesn't yet have an
    active subscription. COMPLETE - The Firewall Manager policy administrator has an active subscription to the
    third-party firewall service in the Amazon Web"""


class GetThirdPartyFirewallAssociationStatusResponseDict(TypedDict):
    third_party_firewall_status: NotRequired[
        ThirdPartyFirewallStatusGetThirdPartyFirewallAssociationStatusResponseOrStr
    ]
    marketplace_onboarding_status: NotRequired[MarketplaceOnboardingStatusOrStr]
