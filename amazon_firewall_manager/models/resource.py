from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Resource(SdkBaseModel):
    uri: str = Field(alias="URI")
    """The resource's universal resource indicator (URI)."""

    account_id: Optional[str] = Field(default=UNSET, alias="AccountId")
    """The Amazon Web Services account ID that the associated resource belongs to."""


class ResourceDict(TypedDict):
    uri: str
    account_id: NotRequired[str]
