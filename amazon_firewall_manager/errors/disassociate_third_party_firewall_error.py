from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DisassociateThirdPartyFirewallErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DisassociateThirdPartyFirewallError:
    def map(self, status_code: int, content: bytes) -> DisassociateThirdPartyFirewallErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


disassociate_third_party_firewall_error_mapper: Final[
    ErrorMapper[DisassociateThirdPartyFirewallErrorBody]
] = _DisassociateThirdPartyFirewallError()
