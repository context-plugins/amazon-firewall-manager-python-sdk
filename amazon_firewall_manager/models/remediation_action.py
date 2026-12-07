from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .create_network_acl_action import CreateNetworkAclAction, CreateNetworkAclActionDict
from .create_network_acl_entries_action import CreateNetworkAclEntriesAction, CreateNetworkAclEntriesActionDict
from .delete_network_acl_entries_action import DeleteNetworkAclEntriesAction, DeleteNetworkAclEntriesActionDict
from .ec2_associate_route_table_action import Ec2AssociateRouteTableAction, Ec2AssociateRouteTableActionDict
from .ec2_copy_route_table_action import Ec2CopyRouteTableAction, Ec2CopyRouteTableActionDict
from .ec2_create_route_action import Ec2CreateRouteAction, Ec2CreateRouteActionDict
from .ec2_create_route_table_action import Ec2CreateRouteTableAction, Ec2CreateRouteTableActionDict
from .ec2_delete_route_action import Ec2DeleteRouteAction, Ec2DeleteRouteActionDict
from .ec2_replace_route_action import Ec2ReplaceRouteAction, Ec2ReplaceRouteActionDict
from .ec2_replace_route_table_association_action import (
    Ec2ReplaceRouteTableAssociationAction,
    Ec2ReplaceRouteTableAssociationActionDict,
)
from .fms_policy_update_firewall_creation_config_action import (
    FmsPolicyUpdateFirewallCreationConfigAction,
    FmsPolicyUpdateFirewallCreationConfigActionDict,
)
from .replace_network_acl_association_action import (
    ReplaceNetworkAclAssociationAction,
    ReplaceNetworkAclAssociationActionDict,
)


class RemediationAction(SdkBaseModel):
    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A description of a remediation action."""

    ec2_create_route_action: Optional[Ec2CreateRouteAction] = Field(default=UNSET, alias="EC2CreateRouteAction")
    ec2_replace_route_action: Optional[Ec2ReplaceRouteAction] = Field(default=UNSET, alias="EC2ReplaceRouteAction")
    ec2_delete_route_action: Optional[Ec2DeleteRouteAction] = Field(default=UNSET, alias="EC2DeleteRouteAction")
    ec2_copy_route_table_action: Optional[Ec2CopyRouteTableAction] = Field(
        default=UNSET, alias="EC2CopyRouteTableAction"
    )
    ec2_replace_route_table_association_action: Optional[Ec2ReplaceRouteTableAssociationAction] = Field(
        default=UNSET, alias="EC2ReplaceRouteTableAssociationAction"
    )
    ec2_associate_route_table_action: Optional[Ec2AssociateRouteTableAction] = Field(
        default=UNSET, alias="EC2AssociateRouteTableAction"
    )
    ec2_create_route_table_action: Optional[Ec2CreateRouteTableAction] = Field(
        default=UNSET, alias="EC2CreateRouteTableAction"
    )
    fms_policy_update_firewall_creation_config_action: Optional[FmsPolicyUpdateFirewallCreationConfigAction] = Field(
        default=UNSET, alias="FMSPolicyUpdateFirewallCreationConfigAction"
    )
    create_network_acl_action: Optional[CreateNetworkAclAction] = Field(default=UNSET, alias="CreateNetworkAclAction")
    replace_network_acl_association_action: Optional[ReplaceNetworkAclAssociationAction] = Field(
        default=UNSET, alias="ReplaceNetworkAclAssociationAction"
    )
    create_network_acl_entries_action: Optional[CreateNetworkAclEntriesAction] = Field(
        default=UNSET, alias="CreateNetworkAclEntriesAction"
    )
    delete_network_acl_entries_action: Optional[DeleteNetworkAclEntriesAction] = Field(
        default=UNSET, alias="DeleteNetworkAclEntriesAction"
    )


class RemediationActionDict(TypedDict):
    description: NotRequired[str]
    ec2_create_route_action: NotRequired[Ec2CreateRouteActionDict]
    ec2_replace_route_action: NotRequired[Ec2ReplaceRouteActionDict]
    ec2_delete_route_action: NotRequired[Ec2DeleteRouteActionDict]
    ec2_copy_route_table_action: NotRequired[Ec2CopyRouteTableActionDict]
    ec2_replace_route_table_association_action: NotRequired[Ec2ReplaceRouteTableAssociationActionDict]
    ec2_associate_route_table_action: NotRequired[Ec2AssociateRouteTableActionDict]
    ec2_create_route_table_action: NotRequired[Ec2CreateRouteTableActionDict]
    fms_policy_update_firewall_creation_config_action: NotRequired[FmsPolicyUpdateFirewallCreationConfigActionDict]
    create_network_acl_action: NotRequired[CreateNetworkAclActionDict]
    replace_network_acl_association_action: NotRequired[ReplaceNetworkAclAssociationActionDict]
    create_network_acl_entries_action: NotRequired[CreateNetworkAclEntriesActionDict]
    delete_network_acl_entries_action: NotRequired[DeleteNetworkAclEntriesActionDict]
