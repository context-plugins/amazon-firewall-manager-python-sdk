from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetComplianceDetailErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetComplianceDetailError:
    def map(self, status_code: int, content: bytes) -> GetComplianceDetailErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_compliance_detail_error_mapper: Final[ErrorMapper[GetComplianceDetailErrorBody]] = _GetComplianceDetailError()
