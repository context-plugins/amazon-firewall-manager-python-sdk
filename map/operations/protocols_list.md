<!-- Generated file — do not edit; regenerated with the SDK. -->

# ProtocolsList — operations

Accessor: `client.protocols_list` · Source: `amazon_firewall_manager/apis/protocols_list.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.protocols_list.delete_protocols_list

- **Route**: `POST /#DeleteProtocolsList`
- **Auth**: `sigv4`
- **Signature**: `def delete_protocols_list(x_amz_target: XAmzTargetFirewallManagementServiceProtocolsListApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteProtocolsListErrorBody]`
- **Error**: `DeleteProtocolsListErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetFirewallManagementServiceProtocolsListApiOrStr` | `amazon_firewall_manager/models/enums/x_amz_target_firewall_management_service_protocols_list_api.py` |
| `DeleteProtocolsListErrorBody` | `amazon_firewall_manager/errors/delete_protocols_list_error.py` |

### client.protocols_list.get_protocols_list

- **Route**: `POST /#GetProtocolsList`
- **Auth**: `sigv4`
- **Signature**: `def get_protocols_list(x_amz_target: XAmzTargetGetProtocolsListOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetProtocolsListErrorBody]`
- **Error**: `GetProtocolsListErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetProtocolsListOrStr` | `amazon_firewall_manager/models/enums/x_amz_target_get_protocols_list.py` |
| `GetProtocolsListErrorBody` | `amazon_firewall_manager/errors/get_protocols_list_error.py` |

### client.protocols_list.list_protocols_lists

- **Route**: `POST /#ListProtocolsLists`
- **Auth**: `sigv4`
- **Signature**: `def list_protocols_lists(x_amz_target: XAmzTargetListProtocolsListsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListProtocolsListsErrorBody]`
- **Error**: `ListProtocolsListsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListProtocolsListsOrStr` | `amazon_firewall_manager/models/enums/x_amz_target_list_protocols_lists.py` |
| `ListProtocolsListsErrorBody` | `amazon_firewall_manager/errors/list_protocols_lists_error.py` |

### client.protocols_list.put_protocols_list

- **Route**: `POST /#PutProtocolsList`
- **Auth**: `sigv4`
- **Signature**: `def put_protocols_list(x_amz_target: XAmzTargetPutProtocolsListOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, PutProtocolsListErrorBody]`
- **Error**: `PutProtocolsListErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetPutProtocolsListOrStr` | `amazon_firewall_manager/models/enums/x_amz_target_put_protocols_list.py` |
| `PutProtocolsListErrorBody` | `amazon_firewall_manager/errors/put_protocols_list_error.py` |

