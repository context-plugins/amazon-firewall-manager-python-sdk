from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status import StatusOrStr


class AdminAccountSummary(SdkBaseModel):
    admin_account: Optional[str] = Field(default=UNSET, alias="AdminAccount")
    """The Amazon Web Services account ID of the Firewall Manager administrator's account."""

    default_admin: Optional[bool] = Field(default=UNSET, alias="DefaultAdmin")
    """A boolean value that indicates if the administrator is the default administrator. If true, then this is the
    default administrator account. The default administrator can manage third-party firewalls and has full
    administrative scope. There is only one default administrator account per organization. For information about
    Firewall Manager default administrator accounts, see Managing Firewall Manager administrators in the Firewall
    Manager Developer Guide."""

    status: Optional[StatusOrStr] = Field(default=UNSET, alias="Status")
    """The current status of the request to onboard a member account as an Firewall Manager administrator. ONBOARDING -
    The account is onboarding to Firewall Manager as an administrator. ONBOARDING_COMPLETE - Firewall Manager The
    account is onboarded to Firewall Manager as an administrator, and can perform actions on the resources defined in
    their AdminScope. OFFBOARDING - The account is being removed as an Firewall Manager administrator.
    OFFBOARDING_COMPLETE - The account has been removed as an Firewall Manager administrator."""


class AdminAccountSummaryDict(TypedDict):
    admin_account: NotRequired[str]
    default_admin: NotRequired[bool]
    status: NotRequired[StatusOrStr]
