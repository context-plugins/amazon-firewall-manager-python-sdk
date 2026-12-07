from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListAppsListsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListAppsListsError:
    def map(self, status_code: int, content: bytes) -> ListAppsListsErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_apps_lists_error_mapper: Final[ErrorMapper[ListAppsListsErrorBody]] = _ListAppsListsError()
