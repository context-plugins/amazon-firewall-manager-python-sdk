<!-- Generated file — do not edit; regenerated with the SDK. -->

# AppsList — operations

Accessor: `client.apps_list` · Source: `amazon_firewall_manager/apis/apps_list.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.apps_list.delete_apps_list

- **Route**: `POST /#DeleteAppsList`
- **Auth**: `sigv4`
- **Signature**: `def delete_apps_list(x_amz_target: XAmzTargetFirewallManagementServiceAppsListApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteAppsListErrorBody]`
- **Error**: `DeleteAppsListErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetFirewallManagementServiceAppsListApiOrStr` | `amazon_firewall_manager/models/enums/x_amz_target_firewall_management_service_apps_list_api.py` |
| `DeleteAppsListErrorBody` | `amazon_firewall_manager/errors/delete_apps_list_error.py` |

### client.apps_list.get_apps_list

- **Route**: `POST /#GetAppsList`
- **Auth**: `sigv4`
- **Signature**: `def get_apps_list(x_amz_target: XAmzTargetGetAppsListOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetAppsListErrorBody]`
- **Error**: `GetAppsListErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetAppsListOrStr` | `amazon_firewall_manager/models/enums/x_amz_target_get_apps_list.py` |
| `GetAppsListErrorBody` | `amazon_firewall_manager/errors/get_apps_list_error.py` |

### client.apps_list.list_apps_lists

- **Route**: `POST /#ListAppsLists`
- **Auth**: `sigv4`
- **Signature**: `def list_apps_lists(x_amz_target: XAmzTargetListAppsListsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListAppsListsErrorBody]`
- **Error**: `ListAppsListsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListAppsListsOrStr` | `amazon_firewall_manager/models/enums/x_amz_target_list_apps_lists.py` |
| `ListAppsListsErrorBody` | `amazon_firewall_manager/errors/list_apps_lists_error.py` |

### client.apps_list.put_apps_list

- **Route**: `POST /#PutAppsList`
- **Auth**: `sigv4`
- **Signature**: `def put_apps_list(x_amz_target: XAmzTargetPutAppsListOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, PutAppsListErrorBody]`
- **Error**: `PutAppsListErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetPutAppsListOrStr` | `amazon_firewall_manager/models/enums/x_amz_target_put_apps_list.py` |
| `PutAppsListErrorBody` | `amazon_firewall_manager/errors/put_apps_list_error.py` |

