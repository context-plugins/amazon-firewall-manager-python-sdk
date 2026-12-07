<!-- Generated file — do not edit; regenerated with the SDK. -->

# MemberAccounts — operations

Accessor: `client.member_accounts` · Source: `amazon_firewall_manager/apis/member_accounts.py` · 1 operation

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.member_accounts.list_member_accounts

- **Route**: `POST /#ListMemberAccounts`
- **Auth**: `sigv4`
- **Signature**: `def list_member_accounts(x_amz_target: XAmzTargetFirewallManagementServiceMemberAccountsApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListMemberAccountsErrorBody]`
- **Error**: `ListMemberAccountsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetFirewallManagementServiceMemberAccountsApiOrStr` | `amazon_firewall_manager/models/enums/x_amz_target_firewall_management_service_member_accounts_api.py` |
| `ListMemberAccountsErrorBody` | `amazon_firewall_manager/errors/list_member_accounts_error.py` |

