from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .compliance_violator import ComplianceViolator, ComplianceViolatorDict


class PolicyComplianceDetail(SdkBaseModel):
    policy_owner: Optional[str] = Field(default=UNSET, alias="PolicyOwner")
    """The Amazon Web Services account that created the Firewall Manager policy."""

    policy_id: Optional[str] = Field(default=UNSET, alias="PolicyId")
    """The ID of the Firewall Manager policy."""

    member_account: Optional[str] = Field(default=UNSET, alias="MemberAccount")
    """The Amazon Web Services account ID."""

    violators: Optional[list[ComplianceViolator]] = Field(default=UNSET, alias="Violators")
    """An array of resources that aren't protected by the WAF or Shield Advanced policy or that aren't in compliance
    with the security group policy."""

    evaluation_limit_exceeded: Optional[bool] = Field(default=UNSET, alias="EvaluationLimitExceeded")
    """Indicates if over 100 resources are noncompliant with the Firewall Manager policy."""

    expired_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="ExpiredAt")
    """A timestamp that indicates when the returned information should be considered out of date."""

    issue_info_map: Optional[dict[str, str]] = Field(default=UNSET, alias="IssueInfoMap")
    """Details about problems with dependent services, such as WAF or Config, and the error message received that
    indicates the problem with the service."""


class PolicyComplianceDetailDict(TypedDict):
    policy_owner: NotRequired[str]
    policy_id: NotRequired[str]
    member_account: NotRequired[str]
    violators: NotRequired[list[ComplianceViolatorDict]]
    evaluation_limit_exceeded: NotRequired[bool]
    expired_at: NotRequired[RFC3339DateTime]
    issue_info_map: NotRequired[dict[str, str]]
