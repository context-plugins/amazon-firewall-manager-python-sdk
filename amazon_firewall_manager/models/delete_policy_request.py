from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DeletePolicyRequest(SdkBaseModel):
    policy_id: str = Field(alias="PolicyId")
    """The ID of the policy that you want to delete. You can retrieve this ID from PutPolicy and ListPolicies."""

    delete_all_policy_resources: Optional[bool] = Field(default=UNSET, alias="DeleteAllPolicyResources")
    """If True, the request performs cleanup according to the policy type. For WAF and Shield Advanced policies, the
    cleanup does the following: Deletes rule groups created by Firewall Manager Removes web ACLs from in-scope resources
    Deletes web ACLs that contain no rules or rule groups For security group policies, the cleanup does the following
    for each security group in the policy: Disassociates the security group from in-scope resources Deletes the security
    group if it was created through Firewall Manager and if it's no longer associated with any resources through another
    policy For security group"""


class DeletePolicyRequestDict(TypedDict):
    policy_id: str
    delete_all_policy_resources: NotRequired[bool]
