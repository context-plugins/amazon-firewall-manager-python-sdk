from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .failed_item import FailedItem, FailedItemDict


class BatchDisassociateResourceResponse(SdkBaseModel):
    resource_set_identifier: str = Field(alias="ResourceSetIdentifier")
    """A unique identifier for the resource set, used in a request to refer to the resource set."""

    failed_items: list[FailedItem] = Field(alias="FailedItems")
    """The resources that failed to disassociate from the resource set."""


class BatchDisassociateResourceResponseDict(TypedDict):
    resource_set_identifier: str
    failed_items: list[FailedItemDict]
