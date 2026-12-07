from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListThirdPartyFirewallFirewallPolicies(str, Enum):
    AWSFMS_20180101_LIST_THIRD_PARTY_FIREWALL_FIREWALL_POLICIES = "AWSFMS_20180101.ListThirdPartyFirewallFirewallPolicies"

    __str__ = str.__str__


XAmzTargetListThirdPartyFirewallFirewallPoliciesOrStr: TypeAlias = Annotated[
    XAmzTargetListThirdPartyFirewallFirewallPolicies | str,
    open_enum_validator(XAmzTargetListThirdPartyFirewallFirewallPolicies),
]
