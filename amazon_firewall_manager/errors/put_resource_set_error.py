from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

PutResourceSetErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _PutResourceSetError:
    def map(self, status_code: int, content: bytes) -> PutResourceSetErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


put_resource_set_error_mapper: Final[ErrorMapper[PutResourceSetErrorBody]] = _PutResourceSetError()
