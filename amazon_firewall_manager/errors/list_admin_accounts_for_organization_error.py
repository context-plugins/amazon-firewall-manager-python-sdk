from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListAdminAccountsForOrganizationErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListAdminAccountsForOrganizationError:
    def map(self, status_code: int, content: bytes) -> ListAdminAccountsForOrganizationErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_admin_accounts_for_organization_error_mapper: Final[
    ErrorMapper[ListAdminAccountsForOrganizationErrorBody]
] = _ListAdminAccountsForOrganizationError()
