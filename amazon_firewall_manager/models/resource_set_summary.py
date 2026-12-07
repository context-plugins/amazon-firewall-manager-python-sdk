from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.resource_set_status import ResourceSetStatusOrStr


class ResourceSetSummary(SdkBaseModel):
    id: Optional[str] = Field(default=UNSET, alias="Id")
    """A unique identifier for the resource set. This ID is returned in the responses to create and list commands. You
    provide it to operations like update and delete."""

    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The descriptive name of the resource set. You can't change the name of a resource set after you create it."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A description of the resource set."""

    last_update_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastUpdateTime")
    """The last time that the resource set was changed."""

    resource_set_status: Optional[ResourceSetStatusOrStr] = Field(default=UNSET, alias="ResourceSetStatus")
    """Indicates whether the resource set is in or out of an admin's Region scope. ACTIVE - The administrator can manage
    and delete the resource set. OUT_OF_ADMIN_SCOPE - The administrator can view the resource set, but they can't edit
    or delete the resource set. Existing protections stay in place. Any new resource that come into scope of the
    resource set won't be protected."""


class ResourceSetSummaryDict(TypedDict):
    id: NotRequired[str]
    name: NotRequired[str]
    description: NotRequired[str]
    last_update_time: NotRequired[RFC3339DateTime]
    resource_set_status: NotRequired[ResourceSetStatusOrStr]
