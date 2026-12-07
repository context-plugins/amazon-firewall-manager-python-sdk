from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteProtocolsListRequest(SdkBaseModel):
    list_id: str = Field(alias="ListId")
    """The ID of the protocols list that you want to delete. You can retrieve this ID from PutProtocolsList,
    ListProtocolsLists, and GetProtocolsLost."""


class DeleteProtocolsListRequestDict(TypedDict):
    list_id: str
