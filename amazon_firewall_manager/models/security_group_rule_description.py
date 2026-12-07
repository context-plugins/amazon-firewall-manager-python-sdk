from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SecurityGroupRuleDescription(SdkBaseModel):
    ipv4_range: Optional[str] = Field(default=UNSET, alias="IPV4Range")
    """The IPv4 ranges for the security group rule."""

    ipv6_range: Optional[str] = Field(default=UNSET, alias="IPV6Range")
    """The IPv6 ranges for the security group rule."""

    prefix_list_id: Optional[str] = Field(default=UNSET, alias="PrefixListId")
    """The ID of the prefix list for the security group rule."""

    protocol: Optional[str] = Field(default=UNSET, alias="Protocol")
    """The IP protocol name (tcp, udp, icmp, icmpv6) or number."""

    from_port: Optional[int] = Field(default=UNSET, alias="FromPort")
    """The start of the port range for the TCP and UDP protocols, or an ICMP/ICMPv6 type number. A value of -1 indicates
    all ICMP/ICMPv6 types."""

    to_port: Optional[int] = Field(default=UNSET, alias="ToPort")
    """The end of the port range for the TCP and UDP protocols, or an ICMP/ICMPv6 code. A value of -1 indicates all
    ICMP/ICMPv6 codes."""


class SecurityGroupRuleDescriptionDict(TypedDict):
    ipv4_range: NotRequired[str]
    ipv6_range: NotRequired[str]
    prefix_list_id: NotRequired[str]
    protocol: NotRequired[str]
    from_port: NotRequired[int]
    to_port: NotRequired[int]
