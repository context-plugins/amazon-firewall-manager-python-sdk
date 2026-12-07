from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.role_status import RoleStatusOrStr


class GetAdminAccountResponse(SdkBaseModel):
    admin_account: Optional[str] = Field(default=UNSET, alias="AdminAccount")
    """The account that is set as the Firewall Manager default administrator."""

    role_status: Optional[RoleStatusOrStr] = Field(default=UNSET, alias="RoleStatus")
    """The status of the account that you set as the Firewall Manager default administrator."""


class GetAdminAccountResponseDict(TypedDict):
    admin_account: NotRequired[str]
    role_status: NotRequired[RoleStatusOrStr]
