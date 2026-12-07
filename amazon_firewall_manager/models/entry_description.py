from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.entry_type import EntryTypeOrStr
from .network_acl_entry import NetworkAclEntry, NetworkAclEntryDict


class EntryDescription(SdkBaseModel):
    entry_detail: Optional[NetworkAclEntry] = Field(default=UNSET, alias="EntryDetail")
    entry_rule_number: Optional[int] = Field(default=UNSET, alias="EntryRuleNumber")
    """The rule number for the entry. ACL entries are processed in ascending order by rule number. In a Firewall Manager
    network ACL policy, Firewall Manager assigns rule numbers."""

    entry_type: Optional[EntryTypeOrStr] = Field(default=UNSET, alias="EntryType")
    """Specifies whether the entry is managed by Firewall Manager or by a user, and, for Firewall Manager-managed
    entries, specifies whether the entry is among those that run first in the network ACL or those that run last."""


class EntryDescriptionDict(TypedDict):
    entry_detail: NotRequired[NetworkAclEntryDict]
    entry_rule_number: NotRequired[int]
    entry_type: NotRequired[EntryTypeOrStr]
