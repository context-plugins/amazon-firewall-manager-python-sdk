from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListMemberAccountsResponse(SdkBaseModel):
    member_accounts: Optional[list[str]] = Field(default=UNSET, alias="MemberAccounts")
    """An array of account IDs."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If you have more member account IDs than the number that you specified for MaxResults in the request, the
    response includes a NextToken value. To list more IDs, submit another ListMemberAccounts request, and specify the
    NextToken value from the response in the NextToken value in the next request."""


class ListMemberAccountsResponseDict(TypedDict):
    member_accounts: NotRequired[list[str]]
    next_token: NotRequired[str]
