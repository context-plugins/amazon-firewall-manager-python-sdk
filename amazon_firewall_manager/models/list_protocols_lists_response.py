from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .protocols_list_data_summary import ProtocolsListDataSummary, ProtocolsListDataSummaryDict


class ListProtocolsListsResponse(SdkBaseModel):
    protocols_lists: Optional[list[ProtocolsListDataSummary]] = Field(default=UNSET, alias="ProtocolsLists")
    """An array of ProtocolsListDataSummary objects."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If you specify a value for MaxResults in your list request, and you have more objects than the maximum, Firewall
    Manager returns this token in the response. You can use this token in subsequent requests to retrieve the next batch
    of objects."""


class ListProtocolsListsResponseDict(TypedDict):
    protocols_lists: NotRequired[list[ProtocolsListDataSummaryDict]]
    next_token: NotRequired[str]
