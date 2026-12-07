from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Type(str, Enum):
    """The service that the policy is using to protect the resources. This specifies the type of policy that is created,
    either an WAF policy, a Shield Advanced policy, or a security group policy. For security group policies, Firewall
    Manager supports one security group for each common policy and for each content audit policy. This is an adjustable
    limit that you can increase by contacting Amazon Web Services Support."""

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


TypeOrStr: TypeAlias = Annotated[Type | str, open_enum_validator(Type)]
