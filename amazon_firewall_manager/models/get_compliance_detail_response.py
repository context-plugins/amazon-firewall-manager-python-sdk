from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .policy_compliance_detail import PolicyComplianceDetail, PolicyComplianceDetailDict


class GetComplianceDetailResponse(SdkBaseModel):
    policy_compliance_detail: Optional[PolicyComplianceDetail] = Field(default=UNSET, alias="PolicyComplianceDetail")


class GetComplianceDetailResponseDict(TypedDict):
    policy_compliance_detail: NotRequired[PolicyComplianceDetailDict]
