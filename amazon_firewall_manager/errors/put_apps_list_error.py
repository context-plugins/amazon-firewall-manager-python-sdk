from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

PutAppsListErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _PutAppsListError:
    def map(self, status_code: int, content: bytes) -> PutAppsListErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


put_apps_list_error_mapper: Final[ErrorMapper[PutAppsListErrorBody]] = _PutAppsListError()
