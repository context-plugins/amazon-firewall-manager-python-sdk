from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class WebAclHasOutOfScopeResourcesViolation(SdkBaseModel):
    web_acl_arn: Optional[str] = Field(default=UNSET, alias="WebACLArn")
    """The Amazon Resource Name (ARN) of the web ACL."""

    out_of_scope_resource_list: Optional[list[str]] = Field(default=UNSET, alias="OutOfScopeResourceList")
    """An array of Amazon Resource Name (ARN) for the resources that are out of scope of the policy and are associated
    with the web ACL."""


class WebAclHasOutOfScopeResourcesViolationDict(TypedDict):
    web_acl_arn: NotRequired[str]
    out_of_scope_resource_list: NotRequired[list[str]]
