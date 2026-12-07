from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListResourceSetsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListResourceSetsError:
    def map(self, status_code: int, content: bytes) -> ListResourceSetsErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_resource_sets_error_mapper: Final[ErrorMapper[ListResourceSetsErrorBody]] = _ListResourceSetsError()
