from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.rule_action import RuleActionOrStr
from .network_acl_icmp_type_code import NetworkAclIcmpTypeCode, NetworkAclIcmpTypeCodeDict
from .network_acl_port_range import NetworkAclPortRange, NetworkAclPortRangeDict


class NetworkAclEntry(SdkBaseModel):
    icmp_type_code: Optional[NetworkAclIcmpTypeCode] = Field(default=UNSET, alias="IcmpTypeCode")
    protocol: str = Field(alias="Protocol")
    """The protocol number. A value of "-1" means all protocols."""

    port_range: Optional[NetworkAclPortRange] = Field(default=UNSET, alias="PortRange")
    cidr_block: Optional[str] = Field(default=UNSET, alias="CidrBlock")
    """The IPv4 network range to allow or deny, in CIDR notation."""

    ipv6_cidr_block: Optional[str] = Field(default=UNSET, alias="Ipv6CidrBlock")
    """The IPv6 network range to allow or deny, in CIDR notation."""

    rule_action: RuleActionOrStr = Field(alias="RuleAction")
    """Indicates whether to allow or deny the traffic that matches the rule."""

    egress: bool = Field(alias="Egress")
    """Indicates whether the rule is an egress, or outbound, rule (applied to traffic leaving the subnet). If it's not
    an egress rule, then it's an ingress, or inbound, rule."""


class NetworkAclEntryDict(TypedDict):
    icmp_type_code: NotRequired[NetworkAclIcmpTypeCodeDict]
    protocol: str
    port_range: NotRequired[NetworkAclPortRangeDict]
    cidr_block: NotRequired[str]
    ipv6_cidr_block: NotRequired[str]
    rule_action: RuleActionOrStr
    egress: bool
