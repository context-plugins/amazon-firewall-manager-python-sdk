from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.service_type import ServiceTypeOrStr


class GetProtectionStatusResponse(SdkBaseModel):
    admin_account_id: Optional[str] = Field(default=UNSET, alias="AdminAccountId")
    """The ID of the Firewall Manager administrator account for this policy."""

    service_type: Optional[ServiceTypeOrStr] = Field(default=UNSET, alias="ServiceType")
    """The service type that is protected by the policy. Currently, this is always SHIELD_ADVANCED."""

    data: Optional[str] = Field(default=UNSET, alias="Data")
    """Details about the attack, including the following: Attack type Account ID ARN of the resource attacked Start time
    of the attack End time of the attack (ongoing attacks will not have an end time) The details are in JSON format."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If you have more objects than the number that you specified for MaxResults in the request, the response includes
    a NextToken value. To list more objects, submit another GetProtectionStatus request, and specify the NextToken value
    from the response in the NextToken value in the next request. Amazon Web Services SDKs provide auto-pagination that
    identify NextToken in a response and make subsequent request calls automatically on your behalf. However, this
    feature is not supported by GetProtectionStatus. You must submit subsequent requests with NextToken using your own
    processes."""


class GetProtectionStatusResponseDict(TypedDict):
    admin_account_id: NotRequired[str]
    service_type: NotRequired[ServiceTypeOrStr]
    data: NotRequired[str]
    next_token: NotRequired[str]
