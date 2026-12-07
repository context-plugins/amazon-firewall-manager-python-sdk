from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class ProtocolsListData(SdkBaseModel):
    list_id: Optional[str] = Field(default=UNSET, alias="ListId")
    """The ID of the Firewall Manager protocols list."""

    list_name: str = Field(alias="ListName")
    """The name of the Firewall Manager protocols list."""

    list_update_token: Optional[str] = Field(default=UNSET, alias="ListUpdateToken")
    """A unique identifier for each update to the list. When you update the list, the update token must match the token
    of the current version of the application list. You can retrieve the update token by getting the list."""

    create_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreateTime")
    """The time that the Firewall Manager protocols list was created."""

    last_update_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastUpdateTime")
    """The time that the Firewall Manager protocols list was last updated."""

    protocols_list: list[str] = Field(alias="ProtocolsList")
    """An array of protocols in the Firewall Manager protocols list."""

    previous_protocols_list: Optional[dict[str, Any]] = Field(default=UNSET, alias="PreviousProtocolsList")
    """A map of previous version numbers to their corresponding protocol arrays."""


class ProtocolsListDataDict(TypedDict):
    list_id: NotRequired[str]
    list_name: str
    list_update_token: NotRequired[str]
    create_time: NotRequired[RFC3339DateTime]
    last_update_time: NotRequired[RFC3339DateTime]
    protocols_list: list[str]
    previous_protocols_list: NotRequired[dict[str, Any]]
