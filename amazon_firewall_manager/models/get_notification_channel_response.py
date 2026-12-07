from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GetNotificationChannelResponse(SdkBaseModel):
    sns_topic_arn: Optional[str] = Field(default=UNSET, alias="SnsTopicArn")
    """The SNS topic that records Firewall Manager activity."""

    sns_role_name: Optional[str] = Field(default=UNSET, alias="SnsRoleName")
    """The IAM role that is used by Firewall Manager to record activity to SNS."""


class GetNotificationChannelResponseDict(TypedDict):
    sns_topic_arn: NotRequired[str]
    sns_role_name: NotRequired[str]
