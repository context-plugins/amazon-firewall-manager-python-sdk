from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .action_target import ActionTarget, ActionTargetDict
from .entry_description import EntryDescription, EntryDescriptionDict


class CreateNetworkAclEntriesAction(SdkBaseModel):
    description: Optional[str] = Field(default=UNSET, alias="Description")
    """Brief description of this remediation action."""

    network_acl_id: Optional[ActionTarget] = Field(default=UNSET, alias="NetworkAclId")
    network_acl_entries_to_be_created: Optional[list[EntryDescription]] = Field(
        default=UNSET, alias="NetworkAclEntriesToBeCreated"
    )
    """Lists the entries that the remediation action would create."""

    fms_can_remediate: Optional[bool] = Field(default=UNSET, alias="FMSCanRemediate")
    """Indicates whether it is possible for Firewall Manager to perform this remediation action. A false value indicates
    that auto remediation is disabled or Firewall Manager is unable to perform the action due to a conflict of some
    kind."""


class CreateNetworkAclEntriesActionDict(TypedDict):
    description: NotRequired[str]
    network_acl_id: NotRequired[ActionTargetDict]
    network_acl_entries_to_be_created: NotRequired[list[EntryDescriptionDict]]
    fms_can_remediate: NotRequired[bool]
