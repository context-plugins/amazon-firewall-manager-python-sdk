from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListMemberAccountsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListMemberAccountsError:
    def map(self, status_code: int, content: bytes) -> ListMemberAccountsErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_member_accounts_error_mapper: Final[ErrorMapper[ListMemberAccountsErrorBody]] = _ListMemberAccountsError()
