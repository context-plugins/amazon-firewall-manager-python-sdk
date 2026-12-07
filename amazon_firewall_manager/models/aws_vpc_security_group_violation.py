from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .partial_match import PartialMatch, PartialMatchDict
from .security_group_remediation_action import SecurityGroupRemediationAction, SecurityGroupRemediationActionDict


class AwsVpcSecurityGroupViolation(SdkBaseModel):
    violation_target: Optional[str] = Field(default=UNSET, alias="ViolationTarget")
    """The security group rule that is being evaluated."""

    violation_target_description: Optional[str] = Field(default=UNSET, alias="ViolationTargetDescription")
    """A description of the security group that violates the policy."""

    partial_matches: Optional[list[PartialMatch]] = Field(default=UNSET, alias="PartialMatches")
    """List of rules specified in the security group of the Firewall Manager policy that partially match the
    ViolationTarget rule."""

    possible_security_group_remediation_actions: Optional[list[SecurityGroupRemediationAction]] = Field(
        default=UNSET, alias="PossibleSecurityGroupRemediationActions"
    )
    """Remediation options for the rule specified in the ViolationTarget."""


class AwsVpcSecurityGroupViolationDict(TypedDict):
    violation_target: NotRequired[str]
    violation_target_description: NotRequired[str]
    partial_matches: NotRequired[list[PartialMatchDict]]
    possible_security_group_remediation_actions: NotRequired[list[SecurityGroupRemediationActionDict]]
