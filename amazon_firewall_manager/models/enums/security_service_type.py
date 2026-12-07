from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SecurityServiceType(str, Enum):
    """The service that the policy is using to protect the resources. This specifies the type of policy that is created,
    either an WAF policy, a Shield Advanced policy, or a security group policy."""

    WAF = "WAF"
    WAFV2 = "WAFV2"
    SHIELD_ADVANCED = "SHIELD_ADVANCED"
    SECURITY_GROUPS_COMMON = "SECURITY_GROUPS_COMMON"
    SECURITY_GROUPS_CONTENT_AUDIT = "SECURITY_GROUPS_CONTENT_AUDIT"
    SECURITY_GROUPS_USAGE_AUDIT = "SECURITY_GROUPS_USAGE_AUDIT"
    NETWORK_FIREWALL = "NETWORK_FIREWALL"
    DNS_FIREWALL = "DNS_FIREWALL"
    THIRD_PARTY_FIREWALL = "THIRD_PARTY_FIREWALL"
    IMPORT_NETWORK_FIREWALL = "IMPORT_NETWORK_FIREWALL"
    NETWORK_ACL_COMMON = "NETWORK_ACL_COMMON"

    __str__ = str.__str__


SecurityServiceTypeOrStr: TypeAlias = Annotated[SecurityServiceType | str, open_enum_validator(SecurityServiceType)]
