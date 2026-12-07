from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .tag_model import TagModel, TagModelDict


class TagResourceRequest(SdkBaseModel):
    resource_arn: str = Field(alias="ResourceArn")
    """The Amazon Resource Name (ARN) of the resource to return tags for. The Firewall Manager resources that support
    tagging are policies, applications lists, and protocols lists."""

    tag_list: list[TagModel] = Field(alias="TagList")
    """The tags to add to the resource."""


class TagResourceRequestDict(TypedDict):
    resource_arn: str
    tag_list: list[TagModelDict]
