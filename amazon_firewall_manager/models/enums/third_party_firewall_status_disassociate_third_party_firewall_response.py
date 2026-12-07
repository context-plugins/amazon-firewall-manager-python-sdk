from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ThirdPartyFirewallStatusDisassociateThirdPartyFirewallResponse(str, Enum):
    """The current status for the disassociation of a Firewall Manager administrators account with a third-party
    firewall."""

    ONBOARDING = "ONBOARDING"
    ONBOARD_COMPLETE = "ONBOARD_COMPLETE"
    OFFBOARDING = "OFFBOARDING"
    OFFBOARD_COMPLETE = "OFFBOARD_COMPLETE"
    NOT_EXIST = "NOT_EXIST"

    __str__ = str.__str__


ThirdPartyFirewallStatusDisassociateThirdPartyFirewallResponseOrStr: TypeAlias = Annotated[
    ThirdPartyFirewallStatusDisassociateThirdPartyFirewallResponse | str,
    open_enum_validator(ThirdPartyFirewallStatusDisassociateThirdPartyFirewallResponse),
]
