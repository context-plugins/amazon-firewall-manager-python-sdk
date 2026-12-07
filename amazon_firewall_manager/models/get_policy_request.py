from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetPolicyRequest(SdkBaseModel):
    policy_id: str = Field(alias="PolicyId")
    """The ID of the Firewall Manager policy that you want the details for."""


class GetPolicyRequestDict(TypedDict):
    policy_id: str
