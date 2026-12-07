from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListComplianceStatusErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListComplianceStatusError:
    def map(self, status_code: int, content: bytes) -> ListComplianceStatusErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_compliance_status_error_mapper: Final[ErrorMapper[ListComplianceStatusErrorBody]] = _ListComplianceStatusError()
