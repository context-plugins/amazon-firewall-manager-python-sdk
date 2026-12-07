from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ProtocolsListDataSummary(SdkBaseModel):
    list_arn: Optional[str] = Field(default=UNSET, alias="ListArn")
    """The Amazon Resource Name (ARN) of the specified protocols list."""

    list_id: Optional[str] = Field(default=UNSET, alias="ListId")
    """The ID of the specified protocols list."""

    list_name: Optional[str] = Field(default=UNSET, alias="ListName")
    """The name of the specified protocols list."""

    protocols_list: Optional[list[str]] = Field(default=UNSET, alias="ProtocolsList")
    """An array of protocols in the Firewall Manager protocols list."""


class ProtocolsListDataSummaryDict(TypedDict):
    list_arn: NotRequired[str]
    list_id: NotRequired[str]
    list_name: NotRequired[str]
    protocols_list: NotRequired[list[str]]
