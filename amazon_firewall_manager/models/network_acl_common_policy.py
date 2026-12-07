from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .network_acl_entry_set import NetworkAclEntrySet, NetworkAclEntrySetDict


class NetworkAclCommonPolicy(SdkBaseModel):
    network_acl_entry_set: NetworkAclEntrySet = Field(alias="NetworkAclEntrySet")


class NetworkAclCommonPolicyDict(TypedDict):
    network_acl_entry_set: NetworkAclEntrySetDict
