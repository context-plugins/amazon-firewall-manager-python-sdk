from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Status(str, Enum):
    """The current status of the request to onboard a member account as an Firewall Manager administrator. ONBOARDING -
    The account is onboarding to Firewall Manager as an administrator. ONBOARDING_COMPLETE - Firewall Manager The
    account is onboarded to Firewall Manager as an administrator, and can perform actions on the resources defined in
    their AdminScope. OFFBOARDING - The account is being removed as an Firewall Manager administrator.
    OFFBOARDING_COMPLETE - The account has been removed as an Firewall Manager administrator."""

    ONBOARDING = "ONBOARDING"
    ONBOARDING_COMPLETE = "ONBOARDING_COMPLETE"
    OFFBOARDING = "OFFBOARDING"
    OFFBOARDING_COMPLETE = "OFFBOARDING_COMPLETE"

    __str__ = str.__str__


StatusOrStr: TypeAlias = Annotated[Status | str, open_enum_validator(Status)]
