from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .policy import Policy, PolicyDict


class PutPolicyResponse(SdkBaseModel):
    policy: Optional[Policy] = Field(default=UNSET, alias="Policy")
    policy_arn: Optional[str] = Field(default=UNSET, alias="PolicyArn")
    """The Amazon Resource Name (ARN) of the policy."""


class PutPolicyResponseDict(TypedDict):
    policy: NotRequired[PolicyDict]
    policy_arn: NotRequired[str]
