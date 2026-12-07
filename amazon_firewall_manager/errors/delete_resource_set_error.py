from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeleteResourceSetErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeleteResourceSetError:
    def map(self, status_code: int, content: bytes) -> DeleteResourceSetErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


delete_resource_set_error_mapper: Final[ErrorMapper[DeleteResourceSetErrorBody]] = _DeleteResourceSetError()
