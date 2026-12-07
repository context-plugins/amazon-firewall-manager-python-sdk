from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .policy import Policy, PolicyDict
from .tag_model import TagModel, TagModelDict


class PutPolicyRequest(SdkBaseModel):
    policy: Policy = Field(alias="Policy")
    tag_list: Optional[list[TagModel]] = Field(default=UNSET, alias="TagList")
    """The tags to add to the Amazon Web Services resource."""


class PutPolicyRequestDict(TypedDict):
    policy: PolicyDict
    tag_list: NotRequired[list[TagModelDict]]
