from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class BatchAssociateResourceRequest(SdkBaseModel):
    resource_set_identifier: str = Field(alias="ResourceSetIdentifier")
    """A unique identifier for the resource set, used in a request to refer to the resource set."""

    items: list[str] = Field(alias="Items")
    """The uniform resource identifiers (URIs) of resources that should be associated to the resource set. The URIs must
    be Amazon Resource Names (ARNs)."""


class BatchAssociateResourceRequestDict(TypedDict):
    resource_set_identifier: str
    items: list[str]
