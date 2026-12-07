from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListProtocolsListsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListProtocolsListsError:
    def map(self, status_code: int, content: bytes) -> ListProtocolsListsErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_protocols_lists_error_mapper: Final[ErrorMapper[ListProtocolsListsErrorBody]] = _ListProtocolsListsError()
