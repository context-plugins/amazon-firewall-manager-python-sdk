from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .app import App, AppDict


class AppsListData(SdkBaseModel):
    list_id: Optional[str] = Field(default=UNSET, alias="ListId")
    """The ID of the Firewall Manager applications list."""

    list_name: str = Field(alias="ListName")
    """The name of the Firewall Manager applications list."""

    list_update_token: Optional[str] = Field(default=UNSET, alias="ListUpdateToken")
    """A unique identifier for each update to the list. When you update the list, the update token must match the token
    of the current version of the application list. You can retrieve the update token by getting the list."""

    create_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreateTime")
    """The time that the Firewall Manager applications list was created."""

    last_update_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastUpdateTime")
    """The time that the Firewall Manager applications list was last updated."""

    apps_list: list[App] = Field(alias="AppsList")
    """An array of applications in the Firewall Manager applications list."""

    previous_apps_list: Optional[dict[str, Any]] = Field(default=UNSET, alias="PreviousAppsList")
    """A map of previous version numbers to their corresponding App object arrays."""


class AppsListDataDict(TypedDict):
    list_id: NotRequired[str]
    list_name: str
    list_update_token: NotRequired[str]
    create_time: NotRequired[RFC3339DateTime]
    last_update_time: NotRequired[RFC3339DateTime]
    apps_list: list[AppDict]
    previous_apps_list: NotRequired[dict[str, Any]]
