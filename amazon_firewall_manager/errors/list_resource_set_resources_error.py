from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListResourceSetResourcesErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListResourceSetResourcesError:
    def map(self, status_code: int, content: bytes) -> ListResourceSetResourcesErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_resource_set_resources_error_mapper: Final[
    ErrorMapper[ListResourceSetResourcesErrorBody]
] = _ListResourceSetResourcesError()
