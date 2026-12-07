<!-- Generated file — do not edit; regenerated with the SDK. -->

# Operations — operations

Accessor: `client.operations` · Source: `amazon_firewall_manager/apis/operations.py` · 13 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.operations.associate_third_party_firewall

- **Route**: `POST /#AssociateThirdPartyFirewall`
- **Auth**: `sigv4`
- **Signature**: `def associate_third_party_firewall(x_amz_target: XAmzTargetFirewallManagementServiceOperationsApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, AssociateThirdPartyFirewallErrorBody]`
- **Error**: `AssociateThirdPartyFirewallErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetFirewallManagementServiceOperationsApiOrStr` | `amazon_firewall_manager/models/enums/x_amz_target_firewall_management_service_operations_api.py` |
| `AssociateThirdPartyFirewallErrorBody` | `amazon_firewall_manager/errors/associate_third_party_firewall_error.py` |

### client.operations.delete_resource_set

- **Route**: `POST /#DeleteResourceSet`
- **Auth**: `sigv4`
- **Signature**: `def delete_resource_set(x_amz_target: XAmzTargetDeleteResourceSetOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteResourceSetErrorBody]`
- **Error**: `DeleteResourceSetErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteResourceSetOrStr` | `amazon_firewall_manager/models/enums/x_amz_target_delete_resource_set.py` |
| `DeleteResourceSetErrorBody` | `amazon_firewall_manager/errors/delete_resource_set_error.py` |

### client.operations.disassociate_third_party_firewall

- **Route**: `POST /#DisassociateThirdPartyFirewall`
- **Auth**: `sigv4`
- **Signature**: `def disassociate_third_party_firewall(x_amz_target: XAmzTargetDisassociateThirdPartyFirewallOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DisassociateThirdPartyFirewallErrorBody]`
- **Error**: `DisassociateThirdPartyFirewallErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDisassociateThirdPartyFirewallOrStr` | `amazon_firewall_manager/models/enums/x_amz_target_disassociate_third_party_firewall.py` |
| `DisassociateThirdPartyFirewallErrorBody` | `amazon_firewall_manager/errors/disassociate_third_party_firewall_error.py` |

### client.operations.get_admin_scope

- **Route**: `POST /#GetAdminScope`
- **Auth**: `sigv4`
- **Signature**: `def get_admin_scope(x_amz_target: XAmzTargetGetAdminScopeOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetAdminScopeErrorBody]`
- **Error**: `GetAdminScopeErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetAdminScopeOrStr` | `amazon_firewall_manager/models/enums/x_amz_target_get_admin_scope.py` |
| `GetAdminScopeErrorBody` | `amazon_firewall_manager/errors/get_admin_scope_error.py` |

### client.operations.get_protection_status

- **Route**: `POST /#GetProtectionStatus`
- **Auth**: `sigv4`
- **Signature**: `def get_protection_status(x_amz_target: XAmzTargetGetProtectionStatusOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetProtectionStatusErrorBody]`
- **Error**: `GetProtectionStatusErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetProtectionStatusOrStr` | `amazon_firewall_manager/models/enums/x_amz_target_get_protection_status.py` |
| `GetProtectionStatusErrorBody` | `amazon_firewall_manager/errors/get_protection_status_error.py` |

### client.operations.get_resource_set

- **Route**: `POST /#GetResourceSet`
- **Auth**: `sigv4`
- **Signature**: `def get_resource_set(x_amz_target: XAmzTargetGetResourceSetOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetResourceSetErrorBody]`
- **Error**: `GetResourceSetErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetResourceSetOrStr` | `amazon_firewall_manager/models/enums/x_amz_target_get_resource_set.py` |
| `GetResourceSetErrorBody` | `amazon_firewall_manager/errors/get_resource_set_error.py` |

### client.operations.get_third_party_firewall_association_status

- **Route**: `POST /#GetThirdPartyFirewallAssociationStatus`
- **Auth**: `sigv4`
- **Signature**: `def get_third_party_firewall_association_status(x_amz_target: XAmzTargetGetThirdPartyFirewallAssociationStatusOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetThirdPartyFirewallAssociationStatusErrorBody]`
- **Error**: `GetThirdPartyFirewallAssociationStatusErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetThirdPartyFirewallAssociationStatusOrStr` | `amazon_firewall_manager/models/enums/x_amz_target_get_third_party_firewall_association_status.py` |
| `GetThirdPartyFirewallAssociationStatusErrorBody` | `amazon_firewall_manager/errors/get_third_party_firewall_association_status_error.py` |

### client.operations.get_violation_details

- **Route**: `POST /#GetViolationDetails`
- **Auth**: `sigv4`
- **Signature**: `def get_violation_details(x_amz_target: XAmzTargetGetViolationDetailsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetViolationDetailsErrorBody]`
- **Error**: `GetViolationDetailsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetViolationDetailsOrStr` | `amazon_firewall_manager/models/enums/x_amz_target_get_violation_details.py` |
| `GetViolationDetailsErrorBody` | `amazon_firewall_manager/errors/get_violation_details_error.py` |

### client.operations.list_admins_managing_account

- **Route**: `POST /#ListAdminsManagingAccount`
- **Auth**: `sigv4`
- **Signature**: `def list_admins_managing_account(x_amz_target: XAmzTargetListAdminsManagingAccountOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListAdminsManagingAccountErrorBody]`
- **Error**: `ListAdminsManagingAccountErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListAdminsManagingAccountOrStr` | `amazon_firewall_manager/models/enums/x_amz_target_list_admins_managing_account.py` |
| `ListAdminsManagingAccountErrorBody` | `amazon_firewall_manager/errors/list_admins_managing_account_error.py` |

### client.operations.list_compliance_status

- **Route**: `POST /#ListComplianceStatus`
- **Auth**: `sigv4`
- **Signature**: `def list_compliance_status(x_amz_target: XAmzTargetListComplianceStatusOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListComplianceStatusErrorBody]`
- **Error**: `ListComplianceStatusErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListComplianceStatusOrStr` | `amazon_firewall_manager/models/enums/x_amz_target_list_compliance_status.py` |
| `ListComplianceStatusErrorBody` | `amazon_firewall_manager/errors/list_compliance_status_error.py` |

### client.operations.list_discovered_resources

- **Route**: `POST /#ListDiscoveredResources`
- **Auth**: `sigv4`
- **Signature**: `def list_discovered_resources(x_amz_target: XAmzTargetListDiscoveredResourcesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListDiscoveredResourcesErrorBody]`
- **Error**: `ListDiscoveredResourcesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListDiscoveredResourcesOrStr` | `amazon_firewall_manager/models/enums/x_amz_target_list_discovered_resources.py` |
| `ListDiscoveredResourcesErrorBody` | `amazon_firewall_manager/errors/list_discovered_resources_error.py` |

### client.operations.list_resource_set_resources

- **Route**: `POST /#ListResourceSetResources`
- **Auth**: `sigv4`
- **Signature**: `def list_resource_set_resources(x_amz_target: XAmzTargetListResourceSetResourcesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListResourceSetResourcesErrorBody]`
- **Error**: `ListResourceSetResourcesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListResourceSetResourcesOrStr` | `amazon_firewall_manager/models/enums/x_amz_target_list_resource_set_resources.py` |
| `ListResourceSetResourcesErrorBody` | `amazon_firewall_manager/errors/list_resource_set_resources_error.py` |

### client.operations.list_third_party_firewall_firewall_policies

- **Route**: `POST /#ListThirdPartyFirewallFirewallPolicies`
- **Auth**: `sigv4`
- **Signature**: `def list_third_party_firewall_firewall_policies(x_amz_target: XAmzTargetListThirdPartyFirewallFirewallPoliciesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListThirdPartyFirewallFirewallPoliciesErrorBody]`
- **Error**: `ListThirdPartyFirewallFirewallPoliciesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListThirdPartyFirewallFirewallPoliciesOrStr` | `amazon_firewall_manager/models/enums/x_amz_target_list_third_party_firewall_firewall_policies.py` |
| `ListThirdPartyFirewallFirewallPoliciesErrorBody` | `amazon_firewall_manager/errors/list_third_party_firewall_firewall_policies_error.py` |

