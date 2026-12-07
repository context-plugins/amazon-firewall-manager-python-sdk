from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ComplianceStatus(str, Enum):
    """Describes an Amazon Web Services account's compliance with the Firewall Manager policy."""

    COMPLIANT = "COMPLIANT"
    NON_COMPLIANT = "NON_COMPLIANT"

    __str__ = str.__str__


ComplianceStatusOrStr: TypeAlias = Annotated[ComplianceStatus | str, open_enum_validator(ComplianceStatus)]
