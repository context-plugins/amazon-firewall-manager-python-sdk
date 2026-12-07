from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .violation_detail import ViolationDetail, ViolationDetailDict


class GetViolationDetailsResponse(SdkBaseModel):
    violation_detail: Optional[ViolationDetail] = Field(default=UNSET, alias="ViolationDetail")


class GetViolationDetailsResponseDict(TypedDict):
    violation_detail: NotRequired[ViolationDetailDict]
