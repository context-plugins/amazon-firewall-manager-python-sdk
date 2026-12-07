from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .protocols_list_data import ProtocolsListData, ProtocolsListDataDict
from .tag_model import TagModel, TagModelDict


class PutProtocolsListRequest(SdkBaseModel):
    protocols_list: ProtocolsListData = Field(alias="ProtocolsList")
    tag_list: Optional[list[TagModel]] = Field(default=UNSET, alias="TagList")
    """The tags associated with the resource."""


class PutProtocolsListRequestDict(TypedDict):
    protocols_list: ProtocolsListDataDict
    tag_list: NotRequired[list[TagModelDict]]
