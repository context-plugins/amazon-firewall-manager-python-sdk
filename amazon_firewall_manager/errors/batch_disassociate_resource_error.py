from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

BatchDisassociateResourceErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _BatchDisassociateResourceError:
    def map(self, status_code: int, content: bytes) -> BatchDisassociateResourceErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


batch_disassociate_resource_error_mapper: Final[
    ErrorMapper[BatchDisassociateResourceErrorBody]
] = _BatchDisassociateResourceError()
