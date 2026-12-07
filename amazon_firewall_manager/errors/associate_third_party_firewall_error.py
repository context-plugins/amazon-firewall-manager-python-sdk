from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

AssociateThirdPartyFirewallErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _AssociateThirdPartyFirewallError:
    def map(self, status_code: int, content: bytes) -> AssociateThirdPartyFirewallErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


associate_third_party_firewall_error_mapper: Final[
    ErrorMapper[AssociateThirdPartyFirewallErrorBody]
] = _AssociateThirdPartyFirewallError()
