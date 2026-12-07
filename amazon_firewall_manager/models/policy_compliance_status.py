from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .evaluation_result import EvaluationResult, EvaluationResultDict


class PolicyComplianceStatus(SdkBaseModel):
    policy_owner: Optional[str] = Field(default=UNSET, alias="PolicyOwner")
    """The Amazon Web Services account that created the Firewall Manager policy."""

    policy_id: Optional[str] = Field(default=UNSET, alias="PolicyId")
    """The ID of the Firewall Manager policy."""

    policy_name: Optional[str] = Field(default=UNSET, alias="PolicyName")
    """The name of the Firewall Manager policy."""

    member_account: Optional[str] = Field(default=UNSET, alias="MemberAccount")
    """The member account ID."""

    evaluation_results: Optional[list[EvaluationResult]] = Field(default=UNSET, alias="EvaluationResults")
    """An array of EvaluationResult objects."""

    last_updated: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastUpdated")
    """Timestamp of the last update to the EvaluationResult objects."""

    issue_info_map: Optional[dict[str, str]] = Field(default=UNSET, alias="IssueInfoMap")
    """Details about problems with dependent services, such as WAF or Config, and the error message received that
    indicates the problem with the service."""


class PolicyComplianceStatusDict(TypedDict):
    policy_owner: NotRequired[str]
    policy_id: NotRequired[str]
    policy_name: NotRequired[str]
    member_account: NotRequired[str]
    evaluation_results: NotRequired[list[EvaluationResultDict]]
    last_updated: NotRequired[RFC3339DateTime]
    issue_info_map: NotRequired[dict[str, str]]
