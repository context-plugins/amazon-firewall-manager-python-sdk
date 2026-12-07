from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class PutNotificationChannelRequest(SdkBaseModel):
    sns_topic_arn: str = Field(alias="SnsTopicArn")
    """The Amazon Resource Name (ARN) of the SNS topic that collects notifications from Firewall Manager."""

    sns_role_name: str = Field(alias="SnsRoleName")
    """The Amazon Resource Name (ARN) of the IAM role that allows Amazon SNS to record Firewall Manager activity."""


class PutNotificationChannelRequestDict(TypedDict):
    sns_topic_arn: str
    sns_role_name: str
