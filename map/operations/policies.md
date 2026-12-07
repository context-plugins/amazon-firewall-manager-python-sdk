<!-- Generated file — do not edit; regenerated with the SDK. -->

# Policies — operations

Accessor: `client.policies` · Source: `amazon_firewall_manager/apis/policies.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.policies.delete_policy

- **Route**: `POST /#DeletePolicy`
- **Auth**: `sigv4`
- **Signature**: `def delete_policy(x_amz_target: XAmzTargetFirewallManagementServicePoliciesApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeletePolicyErrorBody]`
- **Error**: `DeletePolicyErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetFirewallManagementServicePoliciesApiOrStr` | `amazon_firewall_manager/models/enums/x_amz_target_firewall_management_service_policies_api.py` |
| `DeletePolicyErrorBody` | `amazon_firewall_manager/errors/delete_policy_error.py` |

### client.policies.get_policy

- **Route**: `POST /#GetPolicy`
- **Auth**: `sigv4`
- **Signature**: `def get_policy(x_amz_target: XAmzTargetGetPolicyOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetPolicyErrorBody]`
- **Error**: `GetPolicyErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetPolicyOrStr` | `amazon_firewall_manager/models/enums/x_amz_target_get_policy.py` |
| `GetPolicyErrorBody` | `amazon_firewall_manager/errors/get_policy_error.py` |

### client.policies.list_policies

- **Route**: `POST /#ListPolicies`
- **Auth**: `sigv4`
- **Signature**: `def list_policies(x_amz_target: XAmzTargetListPoliciesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListPoliciesErrorBody]`
- **Error**: `ListPoliciesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListPoliciesOrStr` | `amazon_firewall_manager/models/enums/x_amz_target_list_policies.py` |
| `ListPoliciesErrorBody` | `amazon_firewall_manager/errors/list_policies_error.py` |

### client.policies.put_policy

- **Route**: `POST /#PutPolicy`
- **Auth**: `sigv4`
- **Signature**: `def put_policy(x_amz_target: XAmzTargetPutPolicyOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, PutPolicyErrorBody]`
- **Error**: `PutPolicyErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetPutPolicyOrStr` | `amazon_firewall_manager/models/enums/x_amz_target_put_policy.py` |
| `PutPolicyErrorBody` | `amazon_firewall_manager/errors/put_policy_error.py` |

