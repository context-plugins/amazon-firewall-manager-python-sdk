from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .apps_list_data_summary import AppsListDataSummary, AppsListDataSummaryDict


class ListAppsListsResponse(SdkBaseModel):
    apps_lists: Optional[list[AppsListDataSummary]] = Field(default=UNSET, alias="AppsLists")
    """An array of AppsListDataSummary objects."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If you specify a value for MaxResults in your list request, and you have more objects than the maximum, Firewall
    Manager returns this token in the response. You can use this token in subsequent requests to retrieve the next batch
    of objects."""


class ListAppsListsResponseDict(TypedDict):
    apps_lists: NotRequired[list[AppsListDataSummaryDict]]
    next_token: NotRequired[str]
