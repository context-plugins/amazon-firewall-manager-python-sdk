from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .apps_list_data import AppsListData, AppsListDataDict


class PutAppsListResponse(SdkBaseModel):
    apps_list: Optional[AppsListData] = Field(default=UNSET, alias="AppsList")
    apps_list_arn: Optional[str] = Field(default=UNSET, alias="AppsListArn")
    """The Amazon Resource Name (ARN) of the applications list."""


class PutAppsListResponseDict(TypedDict):
    apps_list: NotRequired[AppsListDataDict]
    apps_list_arn: NotRequired[str]
