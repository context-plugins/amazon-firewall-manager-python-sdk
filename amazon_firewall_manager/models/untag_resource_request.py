from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class UntagResourceRequest(SdkBaseModel):
    resource_arn: str = Field(alias="ResourceArn")
    """The Amazon Resource Name (ARN) of the resource to return tags for. The Firewall Manager resources that support
    tagging are policies, applications lists, and protocols lists."""

    tag_keys: list[str] = Field(alias="TagKeys")
    """The keys of the tags to remove from the resource."""


class UntagResourceRequestDict(TypedDict):
    resource_arn: str
    tag_keys: list[str]
