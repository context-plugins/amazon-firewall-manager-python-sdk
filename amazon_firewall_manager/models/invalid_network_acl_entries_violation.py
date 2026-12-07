from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .entry_violation import EntryViolation, EntryViolationDict


class InvalidNetworkAclEntriesViolation(SdkBaseModel):
    vpc: Optional[str] = Field(default=UNSET, alias="Vpc")
    """The VPC where the violation was found."""

    subnet: Optional[str] = Field(default=UNSET, alias="Subnet")
    """The subnet that's associated with the network ACL."""

    subnet_availability_zone: Optional[str] = Field(default=UNSET, alias="SubnetAvailabilityZone")
    """The Availability Zone where the network ACL is in use."""

    current_associated_network_acl: Optional[str] = Field(default=UNSET, alias="CurrentAssociatedNetworkAcl")
    """The network ACL containing the entry violations."""

    entry_violations: Optional[list[EntryViolation]] = Field(default=UNSET, alias="EntryViolations")
    """Detailed information about the entry violations in the network ACL."""


class InvalidNetworkAclEntriesViolationDict(TypedDict):
    vpc: NotRequired[str]
    subnet: NotRequired[str]
    subnet_availability_zone: NotRequired[str]
    current_associated_network_acl: NotRequired[str]
    entry_violations: NotRequired[list[EntryViolationDict]]
