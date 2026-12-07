from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .admin_scope import AdminScope, AdminScopeDict
from .enums.status import StatusOrStr


class GetAdminScopeResponse(SdkBaseModel):
    admin_scope: Optional[AdminScope] = Field(default=UNSET, alias="AdminScope")
    status: Optional[StatusOrStr] = Field(default=UNSET, alias="Status")
    """The current status of the request to onboard a member account as an Firewall Manager administrator. ONBOARDING -
    The account is onboarding to Firewall Manager as an administrator. ONBOARDING_COMPLETE - Firewall Manager The
    account is onboarded to Firewall Manager as an administrator, and can perform actions on the resources defined in
    their AdminScope. OFFBOARDING - The account is being removed as an Firewall Manager administrator.
    OFFBOARDING_COMPLETE - The account has been removed as an Firewall Manager administrator."""


class GetAdminScopeResponseDict(TypedDict):
    admin_scope: NotRequired[AdminScopeDict]
    status: NotRequired[StatusOrStr]
