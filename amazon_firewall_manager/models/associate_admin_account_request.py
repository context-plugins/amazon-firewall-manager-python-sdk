from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class AssociateAdminAccountRequest(SdkBaseModel):
    admin_account: str = Field(alias="AdminAccount")
    """The Amazon Web Services account ID to associate with Firewall Manager as the Firewall Manager default
    administrator account. This account must be a member account of the organization in Organizations whose resources
    you want to protect. For more information about Organizations, see Managing the Amazon Web Services Accounts in Your
    Organization."""


class AssociateAdminAccountRequestDict(TypedDict):
    admin_account: str
