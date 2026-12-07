from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DiscoveredResource(SdkBaseModel):
    uri: Optional[str] = Field(default=UNSET, alias="URI")
    """The universal resource identifier (URI) of the discovered resource."""

    account_id: Optional[str] = Field(default=UNSET, alias="AccountId")
    """The Amazon Web Services account ID associated with the discovered resource."""

    type_: Optional[str] = Field(default=UNSET, alias="Type")
    """The type of the discovered resource."""

    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the discovered resource."""


class DiscoveredResourceDict(TypedDict):
    uri: NotRequired[str]
    account_id: NotRequired[str]
    type_: NotRequired[str]
    name: NotRequired[str]
