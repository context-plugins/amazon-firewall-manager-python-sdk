<!-- Generated file — do not edit; regenerated with the SDK. -->

# NotificationChannel — operations

Accessor: `client.notification_channel` · Source: `amazon_firewall_manager/apis/notification_channel.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.notification_channel.delete_notification_channel

- **Route**: `POST /#DeleteNotificationChannel`
- **Auth**: `sigv4`
- **Signature**: `def delete_notification_channel(x_amz_target: XAmzTargetFirewallManagementServiceNotificationChannelApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteNotificationChannelErrorBody]`
- **Error**: `DeleteNotificationChannelErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetFirewallManagementServiceNotificationChannelApiOrStr` | `amazon_firewall_manager/models/enums/x_amz_target_firewall_management_service_notification_channel_api.py` |
| `DeleteNotificationChannelErrorBody` | `amazon_firewall_manager/errors/delete_notification_channel_error.py` |

### client.notification_channel.get_notification_channel

- **Route**: `POST /#GetNotificationChannel`
- **Auth**: `sigv4`
- **Signature**: `def get_notification_channel(x_amz_target: XAmzTargetGetNotificationChannelOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetNotificationChannelErrorBody]`
- **Error**: `GetNotificationChannelErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetNotificationChannelOrStr` | `amazon_firewall_manager/models/enums/x_amz_target_get_notification_channel.py` |
| `GetNotificationChannelErrorBody` | `amazon_firewall_manager/errors/get_notification_channel_error.py` |

### client.notification_channel.put_notification_channel

- **Route**: `POST /#PutNotificationChannel`
- **Auth**: `sigv4`
- **Signature**: `def put_notification_channel(x_amz_target: XAmzTargetPutNotificationChannelOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, PutNotificationChannelErrorBody]`
- **Error**: `PutNotificationChannelErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetPutNotificationChannelOrStr` | `amazon_firewall_manager/models/enums/x_amz_target_put_notification_channel.py` |
| `PutNotificationChannelErrorBody` | `amazon_firewall_manager/errors/put_notification_channel_error.py` |

