from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PolicyType(str, Enum):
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


PolicyTypeOrStr: TypeAlias = Annotated[PolicyType | str, open_enum_validator(PolicyType)]
