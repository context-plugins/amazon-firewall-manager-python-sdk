from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .admin_scope import AdminScope, AdminScopeDict


class PutAdminAccountRequest(SdkBaseModel):
    admin_account: str = Field(alias="AdminAccount")
    """The Amazon Web Services account ID to add as an Firewall Manager administrator account. The account must be a
    member of the organization that was onboarded to Firewall Manager by AssociateAdminAccount. For more information
    about Organizations, see Managing the Amazon Web Services Accounts in Your Organization."""

    admin_scope: Optional[AdminScope] = Field(default=UNSET, alias="AdminScope")


class PutAdminAccountRequestDict(TypedDict):
    admin_account: str
    admin_scope: NotRequired[AdminScopeDict]
