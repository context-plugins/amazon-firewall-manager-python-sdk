from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeleteAppsListErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeleteAppsListError:
    def map(self, status_code: int, content: bytes) -> DeleteAppsListErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


delete_apps_list_error_mapper: Final[ErrorMapper[DeleteAppsListErrorBody]] = _DeleteAppsListError()
