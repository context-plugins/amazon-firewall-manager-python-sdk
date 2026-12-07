from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

BatchAssociateResourceErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _BatchAssociateResourceError:
    def map(self, status_code: int, content: bytes) -> BatchAssociateResourceErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


batch_associate_resource_error_mapper: Final[
    ErrorMapper[BatchAssociateResourceErrorBody]
] = _BatchAssociateResourceError()
