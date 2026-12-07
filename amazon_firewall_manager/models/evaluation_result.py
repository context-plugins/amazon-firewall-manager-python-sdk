from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.compliance_status import ComplianceStatusOrStr


class EvaluationResult(SdkBaseModel):
    compliance_status: Optional[ComplianceStatusOrStr] = Field(default=UNSET, alias="ComplianceStatus")
    """Describes an Amazon Web Services account's compliance with the Firewall Manager policy."""

    violator_count: Optional[int] = Field(default=UNSET, alias="ViolatorCount")
    """The number of resources that are noncompliant with the specified policy. For WAF and Shield Advanced policies, a
    resource is considered noncompliant if it is not associated with the policy. For security group policies, a resource
    is considered noncompliant if it doesn't comply with the rules of the policy and remediation is disabled or not
    possible."""

    evaluation_limit_exceeded: Optional[bool] = Field(default=UNSET, alias="EvaluationLimitExceeded")
    """Indicates that over 100 resources are noncompliant with the Firewall Manager policy."""


class EvaluationResultDict(TypedDict):
    compliance_status: NotRequired[ComplianceStatusOrStr]
    violator_count: NotRequired[int]
    evaluation_limit_exceeded: NotRequired[bool]
