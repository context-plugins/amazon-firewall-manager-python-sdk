from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

AssociateAdminAccountErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _AssociateAdminAccountError:
    def map(self, status_code: int, content: bytes) -> AssociateAdminAccountErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


associate_admin_account_error_mapper: Final[ErrorMapper[AssociateAdminAccountErrorBody]] = _AssociateAdminAccountError()
