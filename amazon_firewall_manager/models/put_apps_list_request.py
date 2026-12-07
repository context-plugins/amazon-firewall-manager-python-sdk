from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .apps_list_data import AppsListData, AppsListDataDict
from .tag_model import TagModel, TagModelDict


class PutAppsListRequest(SdkBaseModel):
    apps_list: AppsListData = Field(alias="AppsList")
    tag_list: Optional[list[TagModel]] = Field(default=UNSET, alias="TagList")
    """The tags associated with the resource."""


class PutAppsListRequestDict(TypedDict):
    apps_list: AppsListDataDict
    tag_list: NotRequired[list[TagModelDict]]
