from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteAppsListRequest(SdkBaseModel):
    list_id: str = Field(alias="ListId")
    """The ID of the applications list that you want to delete. You can retrieve this ID from PutAppsList,
    ListAppsLists, and GetAppsList."""


class DeleteAppsListRequestDict(TypedDict):
    list_id: str
