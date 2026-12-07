from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetResourceSetErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetResourceSetError:
    def map(self, status_code: int, content: bytes) -> GetResourceSetErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_resource_set_error_mapper: Final[ErrorMapper[GetResourceSetErrorBody]] = _GetResourceSetError()
