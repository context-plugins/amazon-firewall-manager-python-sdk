from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .protocols_list_data import ProtocolsListData, ProtocolsListDataDict


class GetProtocolsListResponse(SdkBaseModel):
    protocols_list: Optional[ProtocolsListData] = Field(default=UNSET, alias="ProtocolsList")
    protocols_list_arn: Optional[str] = Field(default=UNSET, alias="ProtocolsListArn")
    """The Amazon Resource Name (ARN) of the specified protocols list."""


class GetProtocolsListResponseDict(TypedDict):
    protocols_list: NotRequired[ProtocolsListDataDict]
    protocols_list_arn: NotRequired[str]
