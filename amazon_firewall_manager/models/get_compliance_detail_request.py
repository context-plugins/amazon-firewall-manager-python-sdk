from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetComplianceDetailRequest(SdkBaseModel):
    policy_id: str = Field(alias="PolicyId")
    """The ID of the policy that you want to get the details for. PolicyId is returned by PutPolicy and by
    ListPolicies."""

    member_account: str = Field(alias="MemberAccount")
    """The Amazon Web Services account that owns the resources that you want to get the details for."""


class GetComplianceDetailRequestDict(TypedDict):
    policy_id: str
    member_account: str
