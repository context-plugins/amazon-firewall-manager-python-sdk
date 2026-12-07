from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetThirdPartyFirewallAssociationStatusErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetThirdPartyFirewallAssociationStatusError:
    def map(self, status_code: int, content: bytes) -> GetThirdPartyFirewallAssociationStatusErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_third_party_firewall_association_status_error_mapper: Final[
    ErrorMapper[GetThirdPartyFirewallAssociationStatusErrorBody]
] = _GetThirdPartyFirewallAssociationStatusError()
