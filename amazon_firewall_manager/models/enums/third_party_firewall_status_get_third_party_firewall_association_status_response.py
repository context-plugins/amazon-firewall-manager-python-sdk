from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ThirdPartyFirewallStatusGetThirdPartyFirewallAssociationStatusResponse(str, Enum):
    """The current status for setting a Firewall Manager policy administrators account as an administrator of the
    third-party firewall tenant. ONBOARDING - The Firewall Manager policy administrator is being designated as a tenant
    administrator. ONBOARD_COMPLETE - The Firewall Manager policy administrator is designated as a tenant administrator.
    OFFBOARDING - The Firewall Manager policy administrator is being removed as a tenant administrator.
    OFFBOARD_COMPLETE - The Firewall Manager policy administrator has been removed as a tenant administrator. NOT_EXIST
    - The Firewall Manager policy administrator"""

    ONBOARDING = "ONBOARDING"
    ONBOARD_COMPLETE = "ONBOARD_COMPLETE"
    OFFBOARDING = "OFFBOARDING"
    OFFBOARD_COMPLETE = "OFFBOARD_COMPLETE"
    NOT_EXIST = "NOT_EXIST"

    __str__ = str.__str__


ThirdPartyFirewallStatusGetThirdPartyFirewallAssociationStatusResponseOrStr: TypeAlias = Annotated[
    ThirdPartyFirewallStatusGetThirdPartyFirewallAssociationStatusResponse | str,
    open_enum_validator(ThirdPartyFirewallStatusGetThirdPartyFirewallAssociationStatusResponse),
]
