from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DisassociateAdminAccountErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DisassociateAdminAccountError:
    def map(self, status_code: int, content: bytes) -> DisassociateAdminAccountErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


disassociate_admin_account_error_mapper: Final[
    ErrorMapper[DisassociateAdminAccountErrorBody]
] = _DisassociateAdminAccountError()
