from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetViolationDetailsRequest(SdkBaseModel):
    policy_id: str = Field(alias="PolicyId")
    """The ID of the Firewall Manager policy that you want the details for. You can get violation details for the
    following policy types: WAF DNS Firewall Imported Network Firewall Network Firewall Security group content audit
    Network ACL Third-party firewall"""

    member_account: str = Field(alias="MemberAccount")
    """The Amazon Web Services account ID that you want the details for."""

    resource_id: str = Field(alias="ResourceId")
    """The ID of the resource that has violations."""

    resource_type: str = Field(alias="ResourceType")
    """The resource type. This is in the format shown in the Amazon Web Services Resource Types Reference. Supported
    resource types are: AWS::WAFv2::WebACL, AWS::EC2::Instance, AWS::EC2::NetworkInterface, AWS::EC2::SecurityGroup,
    AWS::NetworkFirewall::FirewallPolicy, and AWS::EC2::Subnet."""


class GetViolationDetailsRequestDict(TypedDict):
    policy_id: str
    member_account: str
    resource_id: str
    resource_type: str
