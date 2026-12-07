from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class OrganizationalUnitScope(SdkBaseModel):
    organizational_units: Optional[list[str]] = Field(default=UNSET, alias="OrganizationalUnits")
    """The list of OUs within the organization that the specified Firewall Manager administrator either can or cannot
    apply policies to, based on the value of OrganizationalUnitScope$ExcludeSpecifiedOrganizationalUnits. If
    OrganizationalUnitScope$ExcludeSpecifiedOrganizationalUnits is set to true, then the Firewall Manager administrator
    can apply policies to all OUs in the organization except for the OUs in this list. If
    OrganizationalUnitScope$ExcludeSpecifiedOrganizationalUnits is set to false, then the Firewall Manager administrator
    can only apply policies to the OUs in this list."""

    all_organizational_units_enabled: Optional[bool] = Field(default=UNSET, alias="AllOrganizationalUnitsEnabled")
    """A boolean value that indicates if the administrator can apply policies to all OUs within an organization. If
    true, the administrator can manage all OUs within the organization. You can either enable management of all OUs
    through this operation, or you can specify OUs to manage in OrganizationalUnitScope$OrganizationalUnits. You cannot
    specify both."""

    exclude_specified_organizational_units: Optional[bool] = Field(
        default=UNSET, alias="ExcludeSpecifiedOrganizationalUnits"
    )
    """A boolean value that excludes the OUs in OrganizationalUnitScope$OrganizationalUnits from the administrator's
    scope. If true, the Firewall Manager administrator can apply policies to all OUs in the organization except for the
    OUs listed in OrganizationalUnitScope$OrganizationalUnits. You can either specify a list of OUs to exclude by
    OrganizationalUnitScope$OrganizationalUnits, or you can enable management of all OUs by
    OrganizationalUnitScope$AllOrganizationalUnitsEnabled. You cannot specify both."""


class OrganizationalUnitScopeDict(TypedDict):
    organizational_units: NotRequired[list[str]]
    all_organizational_units_enabled: NotRequired[bool]
    exclude_specified_organizational_units: NotRequired[bool]
