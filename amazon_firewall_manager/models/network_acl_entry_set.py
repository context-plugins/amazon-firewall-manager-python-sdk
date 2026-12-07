from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .network_acl_entry import NetworkAclEntry, NetworkAclEntryDict


class NetworkAclEntrySet(SdkBaseModel):
    first_entries: Optional[list[NetworkAclEntry]] = Field(default=UNSET, alias="FirstEntries")
    """The rules that you want to run first in the Firewall Manager managed network ACLs. Provide these in the order in
    which you want them to run. Firewall Manager will assign the specific rule numbers for you, in the network ACLs that
    it creates. You must specify at least one first entry or one last entry in any network ACL policy."""

    force_remediate_for_first_entries: bool = Field(alias="ForceRemediateForFirstEntries")
    """Applies only when remediation is enabled for the policy as a whole. Firewall Manager uses this setting when it
    finds policy violations that involve conflicts between the custom entries and the policy entries. If forced
    remediation is disabled, Firewall Manager marks the network ACL as noncompliant and does not try to remediate. For
    more information about the remediation behavior, see Remediation for managed network ACLs in the Firewall Manager
    Developer Guide."""

    last_entries: Optional[list[NetworkAclEntry]] = Field(default=UNSET, alias="LastEntries")
    """The rules that you want to run last in the Firewall Manager managed network ACLs. Provide these in the order in
    which you want them to run. Firewall Manager will assign the specific rule numbers for you, in the network ACLs that
    it creates. You must specify at least one first entry or one last entry in any network ACL policy."""

    force_remediate_for_last_entries: bool = Field(alias="ForceRemediateForLastEntries")
    """Applies only when remediation is enabled for the policy as a whole. Firewall Manager uses this setting when it
    finds policy violations that involve conflicts between the custom entries and the policy entries. If forced
    remediation is disabled, Firewall Manager marks the network ACL as noncompliant and does not try to remediate. For
    more information about the remediation behavior, see Remediation for managed network ACLs in the Firewall Manager
    Developer Guide."""


class NetworkAclEntrySetDict(TypedDict):
    first_entries: NotRequired[list[NetworkAclEntryDict]]
    force_remediate_for_first_entries: bool
    last_entries: NotRequired[list[NetworkAclEntryDict]]
    force_remediate_for_last_entries: bool
