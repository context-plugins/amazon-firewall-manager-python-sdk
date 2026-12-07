from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .resource_violation import ResourceViolation, ResourceViolationDict
from .tag_model import TagModel, TagModelDict


class ViolationDetail(SdkBaseModel):
    policy_id: str = Field(alias="PolicyId")
    """The ID of the Firewall Manager policy that the violation details were requested for."""

    member_account: str = Field(alias="MemberAccount")
    """The Amazon Web Services account that the violation details were requested for."""

    resource_id: str = Field(alias="ResourceId")
    """The resource ID that the violation details were requested for."""

    resource_type: str = Field(alias="ResourceType")
    """The resource type that the violation details were requested for."""

    resource_violations: list[ResourceViolation] = Field(alias="ResourceViolations")
    """List of violations for the requested resource."""

    resource_tags: Optional[list[TagModel]] = Field(default=UNSET, alias="ResourceTags")
    """The ResourceTag objects associated with the resource."""

    resource_description: Optional[str] = Field(default=UNSET, alias="ResourceDescription")
    """Brief description for the requested resource."""


class ViolationDetailDict(TypedDict):
    policy_id: str
    member_account: str
    resource_id: str
    resource_type: str
    resource_violations: list[ResourceViolationDict]
    resource_tags: NotRequired[list[TagModelDict]]
    resource_description: NotRequired[str]
