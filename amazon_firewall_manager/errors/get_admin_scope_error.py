from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetAdminScopeErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetAdminScopeError:
    def map(self, status_code: int, content: bytes) -> GetAdminScopeErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_admin_scope_error_mapper: Final[ErrorMapper[GetAdminScopeErrorBody]] = _GetAdminScopeError()
