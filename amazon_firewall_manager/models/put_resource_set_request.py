from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .resource_set import ResourceSet, ResourceSetDict
from .tag_model import TagModel, TagModelDict


class PutResourceSetRequest(SdkBaseModel):
    resource_set: ResourceSet = Field(alias="ResourceSet")
    tag_list: Optional[list[TagModel]] = Field(default=UNSET, alias="TagList")
    """Retrieves the tags associated with the specified resource set. Tags are key:value pairs that you can use to
    categorize and manage your resources, for purposes like billing. For example, you might set the tag key to
    "customer" and the value to the customer name or ID. You can specify one or more tags to add to each Amazon Web
    Services resource, up to 50 tags for a resource."""


class PutResourceSetRequestDict(TypedDict):
    resource_set: ResourceSetDict
    tag_list: NotRequired[list[TagModelDict]]
