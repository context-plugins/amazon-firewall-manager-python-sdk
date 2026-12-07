<!-- Generated file — do not edit; regenerated with the SDK. -->

# AdminAccounts — operations

Accessor: `client.admin_accounts` · Source: `amazon_firewall_manager/apis/admin_accounts.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.admin_accounts.associate_admin_account

- **Route**: `POST /#AssociateAdminAccount`
- **Auth**: `sigv4`
- **Signature**: `def associate_admin_account(x_amz_target: XAmzTargetOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, AssociateAdminAccountErrorBody]`
- **Error**: `AssociateAdminAccountErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetOrStr` | `amazon_firewall_manager/models/enums/x_amz_target.py` |
| `AssociateAdminAccountErrorBody` | `amazon_firewall_manager/errors/associate_admin_account_error.py` |

### client.admin_accounts.disassociate_admin_account

- **Route**: `POST /#DisassociateAdminAccount`
- **Auth**: `sigv4`
- **Signature**: `def disassociate_admin_account(x_amz_target: XAmzTargetDisassociateAdminAccountOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DisassociateAdminAccountErrorBody]`
- **Error**: `DisassociateAdminAccountErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDisassociateAdminAccountOrStr` | `amazon_firewall_manager/models/enums/x_amz_target_disassociate_admin_account.py` |
| `DisassociateAdminAccountErrorBody` | `amazon_firewall_manager/errors/disassociate_admin_account_error.py` |

### client.admin_accounts.get_admin_account

- **Route**: `POST /#GetAdminAccount`
- **Auth**: `sigv4`
- **Signature**: `def get_admin_account(x_amz_target: XAmzTargetGetAdminAccountOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetAdminAccountErrorBody]`
- **Error**: `GetAdminAccountErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetAdminAccountOrStr` | `amazon_firewall_manager/models/enums/x_amz_target_get_admin_account.py` |
| `GetAdminAccountErrorBody` | `amazon_firewall_manager/errors/get_admin_account_error.py` |

### client.admin_accounts.list_admin_accounts_for_organization

- **Route**: `POST /#ListAdminAccountsForOrganization`
- **Auth**: `sigv4`
- **Signature**: `def list_admin_accounts_for_organization(x_amz_target: XAmzTargetListAdminAccountsForOrganizationOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListAdminAccountsForOrganizationErrorBody]`
- **Error**: `ListAdminAccountsForOrganizationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListAdminAccountsForOrganizationOrStr` | `amazon_firewall_manager/models/enums/x_amz_target_list_admin_accounts_for_organization.py` |
| `ListAdminAccountsForOrganizationErrorBody` | `amazon_firewall_manager/errors/list_admin_accounts_for_organization_error.py` |

### client.admin_accounts.put_admin_account

- **Route**: `POST /#PutAdminAccount`
- **Auth**: `sigv4`
- **Signature**: `def put_admin_account(x_amz_target: XAmzTargetPutAdminAccountOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, PutAdminAccountErrorBody]`
- **Error**: `PutAdminAccountErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetPutAdminAccountOrStr` | `amazon_firewall_manager/models/enums/x_amz_target_put_admin_account.py` |
| `PutAdminAccountErrorBody` | `amazon_firewall_manager/errors/put_admin_account_error.py` |

