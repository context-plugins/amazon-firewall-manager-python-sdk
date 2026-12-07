from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class WebAclHasIncompatibleConfigurationViolation(SdkBaseModel):
    web_acl_arn: Optional[str] = Field(default=UNSET, alias="WebACLArn")
    """The Amazon Resource Name (ARN) of the web ACL."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """Information about the problems that Firewall Manager encountered with the web ACL configuration."""


class WebAclHasIncompatibleConfigurationViolationDict(TypedDict):
    web_acl_arn: NotRequired[str]
    description: NotRequired[str]
