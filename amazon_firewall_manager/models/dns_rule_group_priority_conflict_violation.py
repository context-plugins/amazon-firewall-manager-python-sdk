from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DnsRuleGroupPriorityConflictViolation(SdkBaseModel):
    violation_target: Optional[str] = Field(default=UNSET, alias="ViolationTarget")
    """Information about the VPC ID."""

    violation_target_description: Optional[str] = Field(default=UNSET, alias="ViolationTargetDescription")
    """A description of the violation that specifies the VPC and the rule group that's already associated with it."""

    conflicting_priority: Optional[int] = Field(default=UNSET, alias="ConflictingPriority")
    """The priority setting of the two conflicting rule groups."""

    conflicting_policy_id: Optional[str] = Field(default=UNSET, alias="ConflictingPolicyId")
    """The ID of the Firewall Manager DNS Firewall policy that was already applied to the VPC. This policy contains the
    rule group that's already associated with the VPC."""

    unavailable_priorities: Optional[list[int]] = Field(default=UNSET, alias="UnavailablePriorities")
    """The priorities of rule groups that are already associated with the VPC. To retry your operation, choose priority
    settings that aren't in this list for the rule groups in your new DNS Firewall policy."""


class DnsRuleGroupPriorityConflictViolationDict(TypedDict):
    violation_target: NotRequired[str]
    violation_target_description: NotRequired[str]
    conflicting_priority: NotRequired[int]
    conflicting_policy_id: NotRequired[str]
    unavailable_priorities: NotRequired[list[int]]
