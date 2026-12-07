from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListAdminsManagingAccountErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListAdminsManagingAccountError:
    def map(self, status_code: int, content: bytes) -> ListAdminsManagingAccountErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_admins_managing_account_error_mapper: Final[
    ErrorMapper[ListAdminsManagingAccountErrorBody]
] = _ListAdminsManagingAccountError()
