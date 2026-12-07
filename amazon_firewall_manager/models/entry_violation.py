from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .entry_description import EntryDescription, EntryDescriptionDict
from .enums.entry_violation_reason import EntryViolationReasonOrStr


class EntryViolation(SdkBaseModel):
    expected_entry: Optional[EntryDescription] = Field(default=UNSET, alias="ExpectedEntry")
    expected_evaluation_order: Optional[str] = Field(default=UNSET, alias="ExpectedEvaluationOrder")
    """The evaluation location within the ordered list of entries where the ExpectedEntry should be, according to the
    network ACL policy specifications."""

    actual_evaluation_order: Optional[str] = Field(default=UNSET, alias="ActualEvaluationOrder")
    """The evaluation location within the ordered list of entries where the ExpectedEntry is currently located."""

    entry_at_expected_evaluation_order: Optional[EntryDescription] = Field(
        default=UNSET, alias="EntryAtExpectedEvaluationOrder"
    )
    entries_with_conflicts: Optional[list[EntryDescription]] = Field(default=UNSET, alias="EntriesWithConflicts")
    """The list of entries that are in conflict with ExpectedEntry."""

    entry_violation_reasons: Optional[list[EntryViolationReasonOrStr]] = Field(
        default=UNSET, alias="EntryViolationReasons"
    )
    """Descriptions of the violations that Firewall Manager found for these entries."""


class EntryViolationDict(TypedDict):
    expected_entry: NotRequired[EntryDescriptionDict]
    expected_evaluation_order: NotRequired[str]
    actual_evaluation_order: NotRequired[str]
    entry_at_expected_evaluation_order: NotRequired[EntryDescriptionDict]
    entries_with_conflicts: NotRequired[list[EntryDescriptionDict]]
    entry_violation_reasons: NotRequired[list[EntryViolationReasonOrStr]]
