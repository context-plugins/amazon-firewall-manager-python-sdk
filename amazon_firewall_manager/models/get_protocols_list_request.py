from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GetProtocolsListRequest(SdkBaseModel):
    list_id: str = Field(alias="ListId")
    """The ID of the Firewall Manager protocols list that you want the details for."""

    default_list: Optional[bool] = Field(default=UNSET, alias="DefaultList")
    """Specifies whether the list to retrieve is a default list owned by Firewall Manager."""


class GetProtocolsListRequestDict(TypedDict):
    list_id: str
    default_list: NotRequired[bool]
