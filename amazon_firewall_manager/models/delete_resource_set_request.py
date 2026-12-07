from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteResourceSetRequest(SdkBaseModel):
    identifier: str = Field(alias="Identifier")
    """A unique identifier for the resource set, used in a request to refer to the resource set."""


class DeleteResourceSetRequestDict(TypedDict):
    identifier: str
