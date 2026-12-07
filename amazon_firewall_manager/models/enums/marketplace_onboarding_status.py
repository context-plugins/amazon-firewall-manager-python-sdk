from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class MarketplaceOnboardingStatus(str, Enum):
    """The status for subscribing to the third-party firewall vendor in the Amazon Web Services Marketplace.
    NO_SUBSCRIPTION - The Firewall Manager policy administrator isn't subscribed to the third-party firewall service in
    the Amazon Web Services Marketplace. NOT_COMPLETE - The Firewall Manager policy administrator is in the process of
    subscribing to the third-party firewall service in the Amazon Web Services Marketplace, but doesn't yet have an
    active subscription. COMPLETE - The Firewall Manager policy administrator has an active subscription to the
    third-party firewall service in the Amazon Web"""

    NO_SUBSCRIPTION = "NO_SUBSCRIPTION"
    NOT_COMPLETE = "NOT_COMPLETE"
    COMPLETE = "COMPLETE"

    __str__ = str.__str__


MarketplaceOnboardingStatusOrStr: TypeAlias = Annotated[
    MarketplaceOnboardingStatus | str, open_enum_validator(MarketplaceOnboardingStatus)
]
