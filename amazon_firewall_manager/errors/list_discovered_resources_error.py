from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListDiscoveredResourcesErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListDiscoveredResourcesError:
    def map(self, status_code: int, content: bytes) -> ListDiscoveredResourcesErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_discovered_resources_error_mapper: Final[
    ErrorMapper[ListDiscoveredResourcesErrorBody]
] = _ListDiscoveredResourcesError()
