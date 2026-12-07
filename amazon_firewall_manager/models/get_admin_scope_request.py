from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetAdminScopeRequest(SdkBaseModel):
    admin_account: str = Field(alias="AdminAccount")
    """The administrator account that you want to get the details for."""


class GetAdminScopeRequestDict(TypedDict):
    admin_account: str
