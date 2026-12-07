from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeleteProtocolsListErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeleteProtocolsListError:
    def map(self, status_code: int, content: bytes) -> DeleteProtocolsListErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


delete_protocols_list_error_mapper: Final[ErrorMapper[DeleteProtocolsListErrorBody]] = _DeleteProtocolsListError()
