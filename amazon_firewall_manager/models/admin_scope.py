from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .account_scope import AccountScope, AccountScopeDict
from .organizational_unit_scope import OrganizationalUnitScope, OrganizationalUnitScopeDict
from .policy_type_scope import PolicyTypeScope, PolicyTypeScopeDict
from .region_scope import RegionScope, RegionScopeDict


class AdminScope(SdkBaseModel):
    account_scope: Optional[AccountScope] = Field(default=UNSET, alias="AccountScope")
    organizational_unit_scope: Optional[OrganizationalUnitScope] = Field(default=UNSET, alias="OrganizationalUnitScope")
    region_scope: Optional[RegionScope] = Field(default=UNSET, alias="RegionScope")
    policy_type_scope: Optional[PolicyTypeScope] = Field(default=UNSET, alias="PolicyTypeScope")


class AdminScopeDict(TypedDict):
    account_scope: NotRequired[AccountScopeDict]
    organizational_unit_scope: NotRequired[OrganizationalUnitScopeDict]
    region_scope: NotRequired[RegionScopeDict]
    policy_type_scope: NotRequired[PolicyTypeScopeDict]
