from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.resource_set_status import ResourceSetStatusOrStr


class ResourceSet(SdkBaseModel):
    id: Optional[str] = Field(default=UNSET, alias="Id")
    """A unique identifier for the resource set. This ID is returned in the responses to create and list commands. You
    provide it to operations like update and delete."""

    name: str = Field(alias="Name")
    """The descriptive name of the resource set. You can't change the name of a resource set after you create it."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A description of the resource set."""

    update_token: Optional[str] = Field(default=UNSET, alias="UpdateToken")
    """An optional token that you can use for optimistic locking. Firewall Manager returns a token to your requests that
    access the resource set. The token marks the state of the resource set resource at the time of the request. Update
    tokens are not allowed when creating a resource set. After creation, each subsequent update call to the resource set
    requires the update token. To make an unconditional change to the resource set, omit the token in your update
    request. Without the token, Firewall Manager performs your updates regardless of whether the resource set has
    changed since you last retrieved i"""

    resource_type_list: list[str] = Field(alias="ResourceTypeList")
    """Determines the resources that can be associated to the resource set. Depending on your setting for max results
    and the number of resource sets, a single call might not return the full list."""

    last_update_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastUpdateTime")
    """The last time that the resource set was changed."""

    resource_set_status: Optional[ResourceSetStatusOrStr] = Field(default=UNSET, alias="ResourceSetStatus")
    """Indicates whether the resource set is in or out of an admin's Region scope. ACTIVE - The administrator can manage
    and delete the resource set. OUT_OF_ADMIN_SCOPE - The administrator can view the resource set, but they can't edit
    or delete the resource set. Existing protections stay in place. Any new resource that come into scope of the
    resource set won't be protected."""


class ResourceSetDict(TypedDict):
    id: NotRequired[str]
    name: str
    description: NotRequired[str]
    update_token: NotRequired[str]
    resource_type_list: list[str]
    last_update_time: NotRequired[RFC3339DateTime]
    resource_set_status: NotRequired[ResourceSetStatusOrStr]
