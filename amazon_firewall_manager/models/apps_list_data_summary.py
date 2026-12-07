from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .app import App, AppDict


class AppsListDataSummary(SdkBaseModel):
    list_arn: Optional[str] = Field(default=UNSET, alias="ListArn")
    """The Amazon Resource Name (ARN) of the applications list."""

    list_id: Optional[str] = Field(default=UNSET, alias="ListId")
    """The ID of the applications list."""

    list_name: Optional[str] = Field(default=UNSET, alias="ListName")
    """The name of the applications list."""

    apps_list: Optional[list[App]] = Field(default=UNSET, alias="AppsList")
    """An array of App objects in the Firewall Manager applications list."""


class AppsListDataSummaryDict(TypedDict):
    list_arn: NotRequired[str]
    list_id: NotRequired[str]
    list_name: NotRequired[str]
    apps_list: NotRequired[list[AppDict]]
