from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.policy_type import PolicyTypeOrStr


class PolicyTypeScope(SdkBaseModel):
    policy_types: Optional[list[PolicyTypeOrStr]] = Field(default=UNSET, alias="PolicyTypes")
    """The list of policy types that the specified Firewall Manager administrator can manage."""

    all_policy_types_enabled: Optional[bool] = Field(default=UNSET, alias="AllPolicyTypesEnabled")
    """Allows the specified Firewall Manager administrator to manage all Firewall Manager policy types, except for
    third-party policy types. Third-party policy types can only be managed by the Firewall Manager default
    administrator."""


class PolicyTypeScopeDict(TypedDict):
    policy_types: NotRequired[list[PolicyTypeOrStr]]
    all_policy_types_enabled: NotRequired[bool]
