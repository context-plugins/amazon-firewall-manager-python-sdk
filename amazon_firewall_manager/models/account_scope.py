from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AccountScope(SdkBaseModel):
    accounts: Optional[list[str]] = Field(default=UNSET, alias="Accounts")
    """The list of accounts within the organization that the specified Firewall Manager administrator either can or
    cannot apply policies to, based on the value of ExcludeSpecifiedAccounts. If ExcludeSpecifiedAccounts is set to
    true, then the Firewall Manager administrator can apply policies to all members of the organization except for the
    accounts in this list. If ExcludeSpecifiedAccounts is set to false, then the Firewall Manager administrator can only
    apply policies to the accounts in this list."""

    all_accounts_enabled: Optional[bool] = Field(default=UNSET, alias="AllAccountsEnabled")
    """A boolean value that indicates if the administrator can apply policies to all accounts within an organization. If
    true, the administrator can apply policies to all accounts within the organization. You can either enable management
    of all accounts through this operation, or you can specify a list of accounts to manage in AccountScope$Accounts.
    You cannot specify both."""

    exclude_specified_accounts: Optional[bool] = Field(default=UNSET, alias="ExcludeSpecifiedAccounts")
    """A boolean value that excludes the accounts in AccountScope$Accounts from the administrator's scope. If true, the
    Firewall Manager administrator can apply policies to all members of the organization except for the accounts listed
    in AccountScope$Accounts. You can either specify a list of accounts to exclude by AccountScope$Accounts, or you can
    enable management of all accounts by AccountScope$AllAccountsEnabled. You cannot specify both."""


class AccountScopeDict(TypedDict):
    accounts: NotRequired[list[str]]
    all_accounts_enabled: NotRequired[bool]
    exclude_specified_accounts: NotRequired[bool]
