from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .resource_set import ResourceSet, ResourceSetDict


class PutResourceSetResponse(SdkBaseModel):
    resource_set: ResourceSet = Field(alias="ResourceSet")
    resource_set_arn: str = Field(alias="ResourceSetArn")
    """The Amazon Resource Name (ARN) of the resource set."""


class PutResourceSetResponseDict(TypedDict):
    resource_set: ResourceSetDict
    resource_set_arn: str
