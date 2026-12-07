from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.remediation_action_type import RemediationActionTypeOrStr
from .security_group_rule_description import SecurityGroupRuleDescription, SecurityGroupRuleDescriptionDict


class SecurityGroupRemediationAction(SdkBaseModel):
    remediation_action_type: Optional[RemediationActionTypeOrStr] = Field(default=UNSET, alias="RemediationActionType")
    """The remediation action that will be performed."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """Brief description of the action that will be performed."""

    remediation_result: Optional[SecurityGroupRuleDescription] = Field(default=UNSET, alias="RemediationResult")
    is_default_action: Optional[bool] = Field(default=UNSET, alias="IsDefaultAction")
    """Indicates if the current action is the default action."""


class SecurityGroupRemediationActionDict(TypedDict):
    remediation_action_type: NotRequired[RemediationActionTypeOrStr]
    description: NotRequired[str]
    remediation_result: NotRequired[SecurityGroupRuleDescriptionDict]
    is_default_action: NotRequired[bool]
