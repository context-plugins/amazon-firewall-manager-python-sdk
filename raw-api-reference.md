# Raw Reference

**Raw** endpoints, reached through `with_raw_response`, return `ApiResult[T, E]` and never raise for an API error. For the parsed endpoints, see [API Reference](api-reference.md).

> Source: [AmazonFirewallManagerClient](amazon_firewall_manager/client.py)

## AdminAccounts

> Source: [AdminAccounts](amazon_firewall_manager/apis/admin_accounts.py)

<details>
<summary><code>def associate_admin_account(x_amz_target: XAmzTargetOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, AssociateAdminAccountErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Sets a Firewall Manager default administrator account. The Firewall Manager default administrator account can manage third-party firewalls and has full administrative scope that allows administration of all policy types, accounts, organizational units, and Regions. This account must be a member account of the organization in Organizations whose resources you want to protect. For information about working with Firewall Manager administrator accounts, see Managing Firewall Manager administrators in the Firewall Manager Developer Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.admin_accounts.with_raw_response.associate_admin_account(
    XAmzTarget.AWSFMS_20180101_ASSOCIATE_ADMIN_ACCOUNT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AssociateAdminAccountErrorBody
```

**Async**

```python
result = await async_client.admin_accounts.with_raw_response.associate_admin_account(
    XAmzTarget.AWSFMS_20180101_ASSOCIATE_ADMIN_ACCOUNT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AssociateAdminAccountErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetOrStr](amazon_firewall_manager/models/enums/x_amz_target.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_firewall_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_firewall_manager/core/results.py)&#91;None, [AssociateAdminAccountErrorBody](amazon_firewall_manager/errors/associate_admin_account_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[AssociateAdminAccountErrorBody](amazon_firewall_manager/errors/associate_admin_account_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_firewall_manager/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_firewall_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def disassociate_admin_account(x_amz_target: XAmzTargetDisassociateAdminAccountOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DisassociateAdminAccountErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Disassociates an Firewall Manager administrator account. To set a different account as an Firewall Manager administrator, submit a PutAdminAccount request. To set an account as a default administrator account, you must submit an AssociateAdminAccount request. Disassociation of the default administrator account follows the first in, last out principle. If you are the default administrator, all Firewall Manager administrators within the organization must first disassociate their accounts before you can disassociate your account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.admin_accounts.with_raw_response.disassociate_admin_account(
    XAmzTargetDisassociateAdminAccount.AWSFMS_20180101_DISASSOCIATE_ADMIN_ACCOUNT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DisassociateAdminAccountErrorBody
```

**Async**

```python
result = await async_client.admin_accounts.with_raw_response.disassociate_admin_account(
    XAmzTargetDisassociateAdminAccount.AWSFMS_20180101_DISASSOCIATE_ADMIN_ACCOUNT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DisassociateAdminAccountErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDisassociateAdminAccountOrStr](amazon_firewall_manager/models/enums/x_amz_target_disassociate_admin_account.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_firewall_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_firewall_manager/core/results.py)&#91;None, [DisassociateAdminAccountErrorBody](amazon_firewall_manager/errors/disassociate_admin_account_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DisassociateAdminAccountErrorBody](amazon_firewall_manager/errors/disassociate_admin_account_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_firewall_manager/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_firewall_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_admin_account(x_amz_target: XAmzTargetGetAdminAccountOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetAdminAccountErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the Organizations account that is associated with Firewall Manager as the Firewall Manager default administrator.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.admin_accounts.with_raw_response.get_admin_account(
    XAmzTargetGetAdminAccount.AWSFMS_20180101_GET_ADMIN_ACCOUNT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetAdminAccountErrorBody
```

**Async**

```python
result = await async_client.admin_accounts.with_raw_response.get_admin_account(
    XAmzTargetGetAdminAccount.AWSFMS_20180101_GET_ADMIN_ACCOUNT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetAdminAccountErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetAdminAccountOrStr](amazon_firewall_manager/models/enums/x_amz_target_get_admin_account.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_firewall_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_firewall_manager/core/results.py)&#91;None, [GetAdminAccountErrorBody](amazon_firewall_manager/errors/get_admin_account_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetAdminAccountErrorBody](amazon_firewall_manager/errors/get_admin_account_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_firewall_manager/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_firewall_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_admin_accounts_for_organization(x_amz_target: XAmzTargetListAdminAccountsForOrganizationOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListAdminAccountsForOrganizationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a AdminAccounts object that lists the Firewall Manager administrators within the organization that are onboarded to Firewall Manager by AssociateAdminAccount. This operation can be called only from the organization's management account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.admin_accounts.with_raw_response.list_admin_accounts_for_organization(
    XAmzTargetListAdminAccountsForOrganization.AWSFMS_20180101_LIST_ADMIN_ACCOUNTS_FOR_ORGANIZATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListAdminAccountsForOrganizationErrorBody
```

**Async**

```python
result = await async_client.admin_accounts.with_raw_response.list_admin_accounts_for_organization(
    XAmzTargetListAdminAccountsForOrganization.AWSFMS_20180101_LIST_ADMIN_ACCOUNTS_FOR_ORGANIZATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListAdminAccountsForOrganizationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListAdminAccountsForOrganizationOrStr](amazon_firewall_manager/models/enums/x_amz_target_list_admin_accounts_for_organization.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_firewall_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_firewall_manager/core/results.py)&#91;None, [ListAdminAccountsForOrganizationErrorBody](amazon_firewall_manager/errors/list_admin_accounts_for_organization_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListAdminAccountsForOrganizationErrorBody](amazon_firewall_manager/errors/list_admin_accounts_for_organization_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_firewall_manager/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_firewall_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def put_admin_account(x_amz_target: XAmzTargetPutAdminAccountOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, PutAdminAccountErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates or updates an Firewall Manager administrator account. The account must be a member of the organization that was onboarded to Firewall Manager by AssociateAdminAccount. Only the organization's management account can create an Firewall Manager administrator account. When you create an Firewall Manager administrator account, the service checks to see if the account is already a delegated administrator within Organizations. If the account isn't a delegated administrator, Firewall Manager calls Organizations to delegate the account within Organizations. For more information about administrator accounts within Organizations, see Managing the Amazon Web Services Accounts in Your Organization.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.admin_accounts.with_raw_response.put_admin_account(
    XAmzTargetPutAdminAccount.AWSFMS_20180101_PUT_ADMIN_ACCOUNT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutAdminAccountErrorBody
```

**Async**

```python
result = await async_client.admin_accounts.with_raw_response.put_admin_account(
    XAmzTargetPutAdminAccount.AWSFMS_20180101_PUT_ADMIN_ACCOUNT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutAdminAccountErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetPutAdminAccountOrStr](amazon_firewall_manager/models/enums/x_amz_target_put_admin_account.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_firewall_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_firewall_manager/core/results.py)&#91;None, [PutAdminAccountErrorBody](amazon_firewall_manager/errors/put_admin_account_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[PutAdminAccountErrorBody](amazon_firewall_manager/errors/put_admin_account_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_firewall_manager/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_firewall_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## AppsList

> Source: [AppsList](amazon_firewall_manager/apis/apps_list.py)

<details>
<summary><code>def delete_apps_list(x_amz_target: XAmzTargetFirewallManagementServiceAppsListApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteAppsListErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Permanently deletes an Firewall Manager applications list.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.apps_list.with_raw_response.delete_apps_list(
    XAmzTargetFirewallManagementServiceAppsListApi.AWSFMS_20180101_DELETE_APPS_LIST
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteAppsListErrorBody
```

**Async**

```python
result = await async_client.apps_list.with_raw_response.delete_apps_list(
    XAmzTargetFirewallManagementServiceAppsListApi.AWSFMS_20180101_DELETE_APPS_LIST
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteAppsListErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetFirewallManagementServiceAppsListApiOrStr](amazon_firewall_manager/models/enums/x_amz_target_firewall_management_service_apps_list_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_firewall_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_firewall_manager/core/results.py)&#91;None, [DeleteAppsListErrorBody](amazon_firewall_manager/errors/delete_apps_list_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteAppsListErrorBody](amazon_firewall_manager/errors/delete_apps_list_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_firewall_manager/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_firewall_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_apps_list(x_amz_target: XAmzTargetGetAppsListOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetAppsListErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns information about the specified Firewall Manager applications list.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.apps_list.with_raw_response.get_apps_list(XAmzTargetGetAppsList.AWSFMS_20180101_GET_APPS_LIST)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetAppsListErrorBody
```

**Async**

```python
result = await async_client.apps_list.with_raw_response.get_apps_list(
    XAmzTargetGetAppsList.AWSFMS_20180101_GET_APPS_LIST
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetAppsListErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetAppsListOrStr](amazon_firewall_manager/models/enums/x_amz_target_get_apps_list.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_firewall_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_firewall_manager/core/results.py)&#91;None, [GetAppsListErrorBody](amazon_firewall_manager/errors/get_apps_list_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetAppsListErrorBody](amazon_firewall_manager/errors/get_apps_list_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_firewall_manager/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_firewall_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_apps_lists(x_amz_target: XAmzTargetListAppsListsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListAppsListsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns an array of AppsListDataSummary objects.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.apps_list.with_raw_response.list_apps_lists(XAmzTargetListAppsLists.AWSFMS_20180101_LIST_APPS_LISTS)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListAppsListsErrorBody
```

**Async**

```python
result = await async_client.apps_list.with_raw_response.list_apps_lists(
    XAmzTargetListAppsLists.AWSFMS_20180101_LIST_APPS_LISTS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListAppsListsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListAppsListsOrStr](amazon_firewall_manager/models/enums/x_amz_target_list_apps_lists.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_firewall_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_firewall_manager/core/results.py)&#91;None, [ListAppsListsErrorBody](amazon_firewall_manager/errors/list_apps_lists_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListAppsListsErrorBody](amazon_firewall_manager/errors/list_apps_lists_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_firewall_manager/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_firewall_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def put_apps_list(x_amz_target: XAmzTargetPutAppsListOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, PutAppsListErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates an Firewall Manager applications list.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.apps_list.with_raw_response.put_apps_list(XAmzTargetPutAppsList.AWSFMS_20180101_PUT_APPS_LIST)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutAppsListErrorBody
```

**Async**

```python
result = await async_client.apps_list.with_raw_response.put_apps_list(
    XAmzTargetPutAppsList.AWSFMS_20180101_PUT_APPS_LIST
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutAppsListErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetPutAppsListOrStr](amazon_firewall_manager/models/enums/x_amz_target_put_apps_list.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_firewall_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_firewall_manager/core/results.py)&#91;None, [PutAppsListErrorBody](amazon_firewall_manager/errors/put_apps_list_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[PutAppsListErrorBody](amazon_firewall_manager/errors/put_apps_list_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_firewall_manager/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_firewall_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Compliance

> Source: [Compliance](amazon_firewall_manager/apis/compliance.py)

<details>
<summary><code>def get_compliance_detail(x_amz_target: XAmzTargetFirewallManagementServiceComplianceApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetComplianceDetailErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns detailed compliance information about the specified member account. Details include resources that are in and out of compliance with the specified policy. The reasons for resources being considered compliant depend on the Firewall Manager policy type.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.compliance.with_raw_response.get_compliance_detail(
    XAmzTargetFirewallManagementServiceComplianceApi.AWSFMS_20180101_GET_COMPLIANCE_DETAIL
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetComplianceDetailErrorBody
```

**Async**

```python
result = await async_client.compliance.with_raw_response.get_compliance_detail(
    XAmzTargetFirewallManagementServiceComplianceApi.AWSFMS_20180101_GET_COMPLIANCE_DETAIL
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetComplianceDetailErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetFirewallManagementServiceComplianceApiOrStr](amazon_firewall_manager/models/enums/x_amz_target_firewall_management_service_compliance_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_firewall_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_firewall_manager/core/results.py)&#91;None, [GetComplianceDetailErrorBody](amazon_firewall_manager/errors/get_compliance_detail_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetComplianceDetailErrorBody](amazon_firewall_manager/errors/get_compliance_detail_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_firewall_manager/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_firewall_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## MemberAccounts

> Source: [MemberAccounts](amazon_firewall_manager/apis/member_accounts.py)

<details>
<summary><code>def list_member_accounts(x_amz_target: XAmzTargetFirewallManagementServiceMemberAccountsApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListMemberAccountsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a MemberAccounts object that lists the member accounts in the administrator's Amazon Web Services organization. Either an Firewall Manager administrator or the organization's management account can make this request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.member_accounts.with_raw_response.list_member_accounts(
    XAmzTargetFirewallManagementServiceMemberAccountsApi.AWSFMS_20180101_LIST_MEMBER_ACCOUNTS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListMemberAccountsErrorBody
```

**Async**

```python
result = await async_client.member_accounts.with_raw_response.list_member_accounts(
    XAmzTargetFirewallManagementServiceMemberAccountsApi.AWSFMS_20180101_LIST_MEMBER_ACCOUNTS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListMemberAccountsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetFirewallManagementServiceMemberAccountsApiOrStr](amazon_firewall_manager/models/enums/x_amz_target_firewall_management_service_member_accounts_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_firewall_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_firewall_manager/core/results.py)&#91;None, [ListMemberAccountsErrorBody](amazon_firewall_manager/errors/list_member_accounts_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListMemberAccountsErrorBody](amazon_firewall_manager/errors/list_member_accounts_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_firewall_manager/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_firewall_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## NotificationChannel

> Source: [NotificationChannel](amazon_firewall_manager/apis/notification_channel.py)

<details>
<summary><code>def delete_notification_channel(x_amz_target: XAmzTargetFirewallManagementServiceNotificationChannelApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteNotificationChannelErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes an Firewall Manager association with the IAM role and the Amazon Simple Notification Service (SNS) topic that is used to record Firewall Manager SNS logs.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.notification_channel.with_raw_response.delete_notification_channel(
    XAmzTargetFirewallManagementServiceNotificationChannelApi.AWSFMS_20180101_DELETE_NOTIFICATION_CHANNEL
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteNotificationChannelErrorBody
```

**Async**

```python
result = await async_client.notification_channel.with_raw_response.delete_notification_channel(
    XAmzTargetFirewallManagementServiceNotificationChannelApi.AWSFMS_20180101_DELETE_NOTIFICATION_CHANNEL
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteNotificationChannelErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetFirewallManagementServiceNotificationChannelApiOrStr](amazon_firewall_manager/models/enums/x_amz_target_firewall_management_service_notification_channel_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_firewall_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_firewall_manager/core/results.py)&#91;None, [DeleteNotificationChannelErrorBody](amazon_firewall_manager/errors/delete_notification_channel_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteNotificationChannelErrorBody](amazon_firewall_manager/errors/delete_notification_channel_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_firewall_manager/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_firewall_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_notification_channel(x_amz_target: XAmzTargetGetNotificationChannelOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetNotificationChannelErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Information about the Amazon Simple Notification Service (SNS) topic that is used to record Firewall Manager SNS logs.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.notification_channel.with_raw_response.get_notification_channel(
    XAmzTargetGetNotificationChannel.AWSFMS_20180101_GET_NOTIFICATION_CHANNEL
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetNotificationChannelErrorBody
```

**Async**

```python
result = await async_client.notification_channel.with_raw_response.get_notification_channel(
    XAmzTargetGetNotificationChannel.AWSFMS_20180101_GET_NOTIFICATION_CHANNEL
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetNotificationChannelErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetNotificationChannelOrStr](amazon_firewall_manager/models/enums/x_amz_target_get_notification_channel.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_firewall_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_firewall_manager/core/results.py)&#91;None, [GetNotificationChannelErrorBody](amazon_firewall_manager/errors/get_notification_channel_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetNotificationChannelErrorBody](amazon_firewall_manager/errors/get_notification_channel_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_firewall_manager/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_firewall_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def put_notification_channel(x_amz_target: XAmzTargetPutNotificationChannelOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, PutNotificationChannelErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Designates the IAM role and Amazon Simple Notification Service (SNS) topic that Firewall Manager uses to record SNS logs. To perform this action outside of the console, you must first configure the SNS topic's access policy to allow the SnsRoleName to publish SNS logs. If the SnsRoleName provided is a role other than the AWSServiceRoleForFMS service-linked role, this role must have a trust relationship configured to allow the Firewall Manager service principal fms.amazonaws.com to assume this role. For information about configuring an SNS access policy, see Service roles for Firewall Manager in the Firewall Manager Developer Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.notification_channel.with_raw_response.put_notification_channel(
    XAmzTargetPutNotificationChannel.AWSFMS_20180101_PUT_NOTIFICATION_CHANNEL
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutNotificationChannelErrorBody
```

**Async**

```python
result = await async_client.notification_channel.with_raw_response.put_notification_channel(
    XAmzTargetPutNotificationChannel.AWSFMS_20180101_PUT_NOTIFICATION_CHANNEL
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutNotificationChannelErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetPutNotificationChannelOrStr](amazon_firewall_manager/models/enums/x_amz_target_put_notification_channel.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_firewall_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_firewall_manager/core/results.py)&#91;None, [PutNotificationChannelErrorBody](amazon_firewall_manager/errors/put_notification_channel_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[PutNotificationChannelErrorBody](amazon_firewall_manager/errors/put_notification_channel_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_firewall_manager/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_firewall_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Operations

> Source: [Operations](amazon_firewall_manager/apis/operations.py)

<details>
<summary><code>def associate_third_party_firewall(x_amz_target: XAmzTargetFirewallManagementServiceOperationsApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, AssociateThirdPartyFirewallErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Sets the Firewall Manager policy administrator as a tenant administrator of a third-party firewall service. A tenant is an instance of the third-party firewall service that's associated with your Amazon Web Services customer account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.associate_third_party_firewall(
    XAmzTargetFirewallManagementServiceOperationsApi.AWSFMS_20180101_ASSOCIATE_THIRD_PARTY_FIREWALL
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AssociateThirdPartyFirewallErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.associate_third_party_firewall(
    XAmzTargetFirewallManagementServiceOperationsApi.AWSFMS_20180101_ASSOCIATE_THIRD_PARTY_FIREWALL
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AssociateThirdPartyFirewallErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetFirewallManagementServiceOperationsApiOrStr](amazon_firewall_manager/models/enums/x_amz_target_firewall_management_service_operations_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_firewall_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_firewall_manager/core/results.py)&#91;None, [AssociateThirdPartyFirewallErrorBody](amazon_firewall_manager/errors/associate_third_party_firewall_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[AssociateThirdPartyFirewallErrorBody](amazon_firewall_manager/errors/associate_third_party_firewall_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_firewall_manager/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_firewall_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_resource_set(x_amz_target: XAmzTargetDeleteResourceSetOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteResourceSetErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the specified ResourceSet.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.delete_resource_set(
    XAmzTargetDeleteResourceSet.AWSFMS_20180101_DELETE_RESOURCE_SET
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteResourceSetErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.delete_resource_set(
    XAmzTargetDeleteResourceSet.AWSFMS_20180101_DELETE_RESOURCE_SET
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteResourceSetErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteResourceSetOrStr](amazon_firewall_manager/models/enums/x_amz_target_delete_resource_set.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_firewall_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_firewall_manager/core/results.py)&#91;None, [DeleteResourceSetErrorBody](amazon_firewall_manager/errors/delete_resource_set_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteResourceSetErrorBody](amazon_firewall_manager/errors/delete_resource_set_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_firewall_manager/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_firewall_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def disassociate_third_party_firewall(x_amz_target: XAmzTargetDisassociateThirdPartyFirewallOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DisassociateThirdPartyFirewallErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Disassociates a Firewall Manager policy administrator from a third-party firewall tenant. When you call DisassociateThirdPartyFirewall, the third-party firewall vendor deletes all of the firewalls that are associated with the account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.disassociate_third_party_firewall(
    XAmzTargetDisassociateThirdPartyFirewall.AWSFMS_20180101_DISASSOCIATE_THIRD_PARTY_FIREWALL
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DisassociateThirdPartyFirewallErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.disassociate_third_party_firewall(
    XAmzTargetDisassociateThirdPartyFirewall.AWSFMS_20180101_DISASSOCIATE_THIRD_PARTY_FIREWALL
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DisassociateThirdPartyFirewallErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDisassociateThirdPartyFirewallOrStr](amazon_firewall_manager/models/enums/x_amz_target_disassociate_third_party_firewall.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_firewall_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_firewall_manager/core/results.py)&#91;None, [DisassociateThirdPartyFirewallErrorBody](amazon_firewall_manager/errors/disassociate_third_party_firewall_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DisassociateThirdPartyFirewallErrorBody](amazon_firewall_manager/errors/disassociate_third_party_firewall_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_firewall_manager/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_firewall_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_admin_scope(x_amz_target: XAmzTargetGetAdminScopeOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetAdminScopeErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns information about the specified account's administrative scope. The administrative scope defines the resources that an Firewall Manager administrator can manage.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.get_admin_scope(XAmzTargetGetAdminScope.AWSFMS_20180101_GET_ADMIN_SCOPE)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetAdminScopeErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_admin_scope(
    XAmzTargetGetAdminScope.AWSFMS_20180101_GET_ADMIN_SCOPE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetAdminScopeErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetAdminScopeOrStr](amazon_firewall_manager/models/enums/x_amz_target_get_admin_scope.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_firewall_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_firewall_manager/core/results.py)&#91;None, [GetAdminScopeErrorBody](amazon_firewall_manager/errors/get_admin_scope_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetAdminScopeErrorBody](amazon_firewall_manager/errors/get_admin_scope_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_firewall_manager/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_firewall_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_protection_status(x_amz_target: XAmzTargetGetProtectionStatusOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetProtectionStatusErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

If you created a Shield Advanced policy, returns policy-level attack summary information in the event of a potential DDoS attack. Other policy types are currently unsupported.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.get_protection_status(
    XAmzTargetGetProtectionStatus.AWSFMS_20180101_GET_PROTECTION_STATUS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetProtectionStatusErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_protection_status(
    XAmzTargetGetProtectionStatus.AWSFMS_20180101_GET_PROTECTION_STATUS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetProtectionStatusErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetProtectionStatusOrStr](amazon_firewall_manager/models/enums/x_amz_target_get_protection_status.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_firewall_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_firewall_manager/core/results.py)&#91;None, [GetProtectionStatusErrorBody](amazon_firewall_manager/errors/get_protection_status_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetProtectionStatusErrorBody](amazon_firewall_manager/errors/get_protection_status_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_firewall_manager/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_firewall_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_resource_set(x_amz_target: XAmzTargetGetResourceSetOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetResourceSetErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets information about a specific resource set.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.get_resource_set(XAmzTargetGetResourceSet.AWSFMS_20180101_GET_RESOURCE_SET)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetResourceSetErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_resource_set(
    XAmzTargetGetResourceSet.AWSFMS_20180101_GET_RESOURCE_SET
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetResourceSetErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetResourceSetOrStr](amazon_firewall_manager/models/enums/x_amz_target_get_resource_set.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_firewall_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_firewall_manager/core/results.py)&#91;None, [GetResourceSetErrorBody](amazon_firewall_manager/errors/get_resource_set_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetResourceSetErrorBody](amazon_firewall_manager/errors/get_resource_set_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_firewall_manager/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_firewall_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_third_party_firewall_association_status(x_amz_target: XAmzTargetGetThirdPartyFirewallAssociationStatusOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetThirdPartyFirewallAssociationStatusErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

The onboarding status of a Firewall Manager admin account to third-party firewall vendor tenant.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.get_third_party_firewall_association_status(
    XAmzTargetGetThirdPartyFirewallAssociationStatus.AWSFMS_20180101_GET_THIRD_PARTY_FIREWALL_ASSOCIATION_STATUS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetThirdPartyFirewallAssociationStatusErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_third_party_firewall_association_status(
    XAmzTargetGetThirdPartyFirewallAssociationStatus.AWSFMS_20180101_GET_THIRD_PARTY_FIREWALL_ASSOCIATION_STATUS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetThirdPartyFirewallAssociationStatusErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetThirdPartyFirewallAssociationStatusOrStr](amazon_firewall_manager/models/enums/x_amz_target_get_third_party_firewall_association_status.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_firewall_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_firewall_manager/core/results.py)&#91;None, [GetThirdPartyFirewallAssociationStatusErrorBody](amazon_firewall_manager/errors/get_third_party_firewall_association_status_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetThirdPartyFirewallAssociationStatusErrorBody](amazon_firewall_manager/errors/get_third_party_firewall_association_status_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_firewall_manager/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_firewall_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_violation_details(x_amz_target: XAmzTargetGetViolationDetailsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetViolationDetailsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves violations for a resource based on the specified Firewall Manager policy and Amazon Web Services account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.get_violation_details(
    XAmzTargetGetViolationDetails.AWSFMS_20180101_GET_VIOLATION_DETAILS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetViolationDetailsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_violation_details(
    XAmzTargetGetViolationDetails.AWSFMS_20180101_GET_VIOLATION_DETAILS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetViolationDetailsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetViolationDetailsOrStr](amazon_firewall_manager/models/enums/x_amz_target_get_violation_details.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_firewall_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_firewall_manager/core/results.py)&#91;None, [GetViolationDetailsErrorBody](amazon_firewall_manager/errors/get_violation_details_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetViolationDetailsErrorBody](amazon_firewall_manager/errors/get_violation_details_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_firewall_manager/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_firewall_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_admins_managing_account(x_amz_target: XAmzTargetListAdminsManagingAccountOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListAdminsManagingAccountErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the accounts that are managing the specified Organizations member account. This is useful for any member account so that they can view the accounts who are managing their account. This operation only returns the managing administrators that have the requested account within their AdminScope.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_admins_managing_account(
    XAmzTargetListAdminsManagingAccount.AWSFMS_20180101_LIST_ADMINS_MANAGING_ACCOUNT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListAdminsManagingAccountErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_admins_managing_account(
    XAmzTargetListAdminsManagingAccount.AWSFMS_20180101_LIST_ADMINS_MANAGING_ACCOUNT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListAdminsManagingAccountErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListAdminsManagingAccountOrStr](amazon_firewall_manager/models/enums/x_amz_target_list_admins_managing_account.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_firewall_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_firewall_manager/core/results.py)&#91;None, [ListAdminsManagingAccountErrorBody](amazon_firewall_manager/errors/list_admins_managing_account_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListAdminsManagingAccountErrorBody](amazon_firewall_manager/errors/list_admins_managing_account_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_firewall_manager/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_firewall_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_compliance_status(x_amz_target: XAmzTargetListComplianceStatusOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListComplianceStatusErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns an array of PolicyComplianceStatus objects. Use PolicyComplianceStatus to get a summary of which member accounts are protected by the specified policy.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_compliance_status(
    XAmzTargetListComplianceStatus.AWSFMS_20180101_LIST_COMPLIANCE_STATUS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListComplianceStatusErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_compliance_status(
    XAmzTargetListComplianceStatus.AWSFMS_20180101_LIST_COMPLIANCE_STATUS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListComplianceStatusErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListComplianceStatusOrStr](amazon_firewall_manager/models/enums/x_amz_target_list_compliance_status.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_firewall_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_firewall_manager/core/results.py)&#91;None, [ListComplianceStatusErrorBody](amazon_firewall_manager/errors/list_compliance_status_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListComplianceStatusErrorBody](amazon_firewall_manager/errors/list_compliance_status_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_firewall_manager/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_firewall_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_discovered_resources(x_amz_target: XAmzTargetListDiscoveredResourcesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListDiscoveredResourcesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns an array of resources in the organization's accounts that are available to be associated with a resource set.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_discovered_resources(
    XAmzTargetListDiscoveredResources.AWSFMS_20180101_LIST_DISCOVERED_RESOURCES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListDiscoveredResourcesErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_discovered_resources(
    XAmzTargetListDiscoveredResources.AWSFMS_20180101_LIST_DISCOVERED_RESOURCES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListDiscoveredResourcesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListDiscoveredResourcesOrStr](amazon_firewall_manager/models/enums/x_amz_target_list_discovered_resources.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_firewall_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_firewall_manager/core/results.py)&#91;None, [ListDiscoveredResourcesErrorBody](amazon_firewall_manager/errors/list_discovered_resources_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListDiscoveredResourcesErrorBody](amazon_firewall_manager/errors/list_discovered_resources_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_firewall_manager/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_firewall_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_resource_set_resources(x_amz_target: XAmzTargetListResourceSetResourcesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListResourceSetResourcesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns an array of resources that are currently associated to a resource set.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_resource_set_resources(
    XAmzTargetListResourceSetResources.AWSFMS_20180101_LIST_RESOURCE_SET_RESOURCES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListResourceSetResourcesErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_resource_set_resources(
    XAmzTargetListResourceSetResources.AWSFMS_20180101_LIST_RESOURCE_SET_RESOURCES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListResourceSetResourcesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListResourceSetResourcesOrStr](amazon_firewall_manager/models/enums/x_amz_target_list_resource_set_resources.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_firewall_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_firewall_manager/core/results.py)&#91;None, [ListResourceSetResourcesErrorBody](amazon_firewall_manager/errors/list_resource_set_resources_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListResourceSetResourcesErrorBody](amazon_firewall_manager/errors/list_resource_set_resources_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_firewall_manager/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_firewall_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_third_party_firewall_firewall_policies(x_amz_target: XAmzTargetListThirdPartyFirewallFirewallPoliciesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListThirdPartyFirewallFirewallPoliciesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves a list of all of the third-party firewall policies that are associated with the third-party firewall administrator's account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_third_party_firewall_firewall_policies(
    XAmzTargetListThirdPartyFirewallFirewallPolicies.AWSFMS_20180101_LIST_THIRD_PARTY_FIREWALL_FIREWALL_POLICIES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListThirdPartyFirewallFirewallPoliciesErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_third_party_firewall_firewall_policies(
    XAmzTargetListThirdPartyFirewallFirewallPolicies.AWSFMS_20180101_LIST_THIRD_PARTY_FIREWALL_FIREWALL_POLICIES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListThirdPartyFirewallFirewallPoliciesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListThirdPartyFirewallFirewallPoliciesOrStr](amazon_firewall_manager/models/enums/x_amz_target_list_third_party_firewall_firewall_policies.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_firewall_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_firewall_manager/core/results.py)&#91;None, [ListThirdPartyFirewallFirewallPoliciesErrorBody](amazon_firewall_manager/errors/list_third_party_firewall_firewall_policies_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListThirdPartyFirewallFirewallPoliciesErrorBody](amazon_firewall_manager/errors/list_third_party_firewall_firewall_policies_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_firewall_manager/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_firewall_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Policies

> Source: [Policies](amazon_firewall_manager/apis/policies.py)

<details>
<summary><code>def delete_policy(x_amz_target: XAmzTargetFirewallManagementServicePoliciesApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeletePolicyErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Permanently deletes an Firewall Manager policy.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.policies.with_raw_response.delete_policy(
    XAmzTargetFirewallManagementServicePoliciesApi.AWSFMS_20180101_DELETE_POLICY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeletePolicyErrorBody
```

**Async**

```python
result = await async_client.policies.with_raw_response.delete_policy(
    XAmzTargetFirewallManagementServicePoliciesApi.AWSFMS_20180101_DELETE_POLICY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeletePolicyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetFirewallManagementServicePoliciesApiOrStr](amazon_firewall_manager/models/enums/x_amz_target_firewall_management_service_policies_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_firewall_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_firewall_manager/core/results.py)&#91;None, [DeletePolicyErrorBody](amazon_firewall_manager/errors/delete_policy_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeletePolicyErrorBody](amazon_firewall_manager/errors/delete_policy_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_firewall_manager/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_firewall_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_policy(x_amz_target: XAmzTargetGetPolicyOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetPolicyErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns information about the specified Firewall Manager policy.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.policies.with_raw_response.get_policy(XAmzTargetGetPolicy.AWSFMS_20180101_GET_POLICY)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetPolicyErrorBody
```

**Async**

```python
result = await async_client.policies.with_raw_response.get_policy(XAmzTargetGetPolicy.AWSFMS_20180101_GET_POLICY)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetPolicyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetPolicyOrStr](amazon_firewall_manager/models/enums/x_amz_target_get_policy.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_firewall_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_firewall_manager/core/results.py)&#91;None, [GetPolicyErrorBody](amazon_firewall_manager/errors/get_policy_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetPolicyErrorBody](amazon_firewall_manager/errors/get_policy_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_firewall_manager/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_firewall_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_policies(x_amz_target: XAmzTargetListPoliciesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListPoliciesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns an array of PolicySummary objects.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.policies.with_raw_response.list_policies(XAmzTargetListPolicies.AWSFMS_20180101_LIST_POLICIES)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListPoliciesErrorBody
```

**Async**

```python
result = await async_client.policies.with_raw_response.list_policies(
    XAmzTargetListPolicies.AWSFMS_20180101_LIST_POLICIES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListPoliciesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListPoliciesOrStr](amazon_firewall_manager/models/enums/x_amz_target_list_policies.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_firewall_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_firewall_manager/core/results.py)&#91;None, [ListPoliciesErrorBody](amazon_firewall_manager/errors/list_policies_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListPoliciesErrorBody](amazon_firewall_manager/errors/list_policies_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_firewall_manager/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_firewall_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def put_policy(x_amz_target: XAmzTargetPutPolicyOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, PutPolicyErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates an Firewall Manager policy. A Firewall Manager policy is specific to the individual policy type. If you want to enforce multiple policy types across accounts, you can create multiple policies. You can create more than one policy for each type. If you add a new account to an organization that you created with Organizations, Firewall Manager automatically applies the policy to the resources in that account that are within scope of the policy. Firewall Manager provides the following types of policies: WAF policy - This policy applies WAF web ACL protections to specified accounts and resources. Shield Advanced policy - This policy applies Shield Advanced protection to specified accounts and resources. Security Groups policy - This type of policy gives you control over security groups that are in use throughout your organization in Organizations and lets you enforce a baseline set of rules across your organization. Network ACL policy - This type of policy gives you control over the network ACLs that are in use throughout your organization in Organizations and lets you enforce a baseline set of first and last network ACL rules across your organization. Network Firewall policy - T

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.policies.with_raw_response.put_policy(XAmzTargetPutPolicy.AWSFMS_20180101_PUT_POLICY)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutPolicyErrorBody
```

**Async**

```python
result = await async_client.policies.with_raw_response.put_policy(XAmzTargetPutPolicy.AWSFMS_20180101_PUT_POLICY)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutPolicyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetPutPolicyOrStr](amazon_firewall_manager/models/enums/x_amz_target_put_policy.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_firewall_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_firewall_manager/core/results.py)&#91;None, [PutPolicyErrorBody](amazon_firewall_manager/errors/put_policy_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[PutPolicyErrorBody](amazon_firewall_manager/errors/put_policy_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_firewall_manager/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_firewall_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## ProtocolsList

> Source: [ProtocolsList](amazon_firewall_manager/apis/protocols_list.py)

<details>
<summary><code>def delete_protocols_list(x_amz_target: XAmzTargetFirewallManagementServiceProtocolsListApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteProtocolsListErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Permanently deletes an Firewall Manager protocols list.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.protocols_list.with_raw_response.delete_protocols_list(
    XAmzTargetFirewallManagementServiceProtocolsListApi.AWSFMS_20180101_DELETE_PROTOCOLS_LIST
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteProtocolsListErrorBody
```

**Async**

```python
result = await async_client.protocols_list.with_raw_response.delete_protocols_list(
    XAmzTargetFirewallManagementServiceProtocolsListApi.AWSFMS_20180101_DELETE_PROTOCOLS_LIST
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteProtocolsListErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetFirewallManagementServiceProtocolsListApiOrStr](amazon_firewall_manager/models/enums/x_amz_target_firewall_management_service_protocols_list_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_firewall_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_firewall_manager/core/results.py)&#91;None, [DeleteProtocolsListErrorBody](amazon_firewall_manager/errors/delete_protocols_list_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteProtocolsListErrorBody](amazon_firewall_manager/errors/delete_protocols_list_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_firewall_manager/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_firewall_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_protocols_list(x_amz_target: XAmzTargetGetProtocolsListOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetProtocolsListErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns information about the specified Firewall Manager protocols list.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.protocols_list.with_raw_response.get_protocols_list(
    XAmzTargetGetProtocolsList.AWSFMS_20180101_GET_PROTOCOLS_LIST
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetProtocolsListErrorBody
```

**Async**

```python
result = await async_client.protocols_list.with_raw_response.get_protocols_list(
    XAmzTargetGetProtocolsList.AWSFMS_20180101_GET_PROTOCOLS_LIST
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetProtocolsListErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetProtocolsListOrStr](amazon_firewall_manager/models/enums/x_amz_target_get_protocols_list.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_firewall_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_firewall_manager/core/results.py)&#91;None, [GetProtocolsListErrorBody](amazon_firewall_manager/errors/get_protocols_list_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetProtocolsListErrorBody](amazon_firewall_manager/errors/get_protocols_list_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_firewall_manager/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_firewall_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_protocols_lists(x_amz_target: XAmzTargetListProtocolsListsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListProtocolsListsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns an array of ProtocolsListDataSummary objects.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.protocols_list.with_raw_response.list_protocols_lists(
    XAmzTargetListProtocolsLists.AWSFMS_20180101_LIST_PROTOCOLS_LISTS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListProtocolsListsErrorBody
```

**Async**

```python
result = await async_client.protocols_list.with_raw_response.list_protocols_lists(
    XAmzTargetListProtocolsLists.AWSFMS_20180101_LIST_PROTOCOLS_LISTS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListProtocolsListsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListProtocolsListsOrStr](amazon_firewall_manager/models/enums/x_amz_target_list_protocols_lists.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_firewall_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_firewall_manager/core/results.py)&#91;None, [ListProtocolsListsErrorBody](amazon_firewall_manager/errors/list_protocols_lists_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListProtocolsListsErrorBody](amazon_firewall_manager/errors/list_protocols_lists_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_firewall_manager/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_firewall_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def put_protocols_list(x_amz_target: XAmzTargetPutProtocolsListOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, PutProtocolsListErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates an Firewall Manager protocols list.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.protocols_list.with_raw_response.put_protocols_list(
    XAmzTargetPutProtocolsList.AWSFMS_20180101_PUT_PROTOCOLS_LIST
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutProtocolsListErrorBody
```

**Async**

```python
result = await async_client.protocols_list.with_raw_response.put_protocols_list(
    XAmzTargetPutProtocolsList.AWSFMS_20180101_PUT_PROTOCOLS_LIST
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutProtocolsListErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetPutProtocolsListOrStr](amazon_firewall_manager/models/enums/x_amz_target_put_protocols_list.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_firewall_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_firewall_manager/core/results.py)&#91;None, [PutProtocolsListErrorBody](amazon_firewall_manager/errors/put_protocols_list_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[PutProtocolsListErrorBody](amazon_firewall_manager/errors/put_protocols_list_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_firewall_manager/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_firewall_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Resources

> Source: [Resources](amazon_firewall_manager/apis/resources.py)

<details>
<summary><code>def batch_associate_resource(x_amz_target: XAmzTargetFirewallManagementServiceResourcesApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, BatchAssociateResourceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Associate resources to a Firewall Manager resource set.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.resources.with_raw_response.batch_associate_resource(
    XAmzTargetFirewallManagementServiceResourcesApi.AWSFMS_20180101_BATCH_ASSOCIATE_RESOURCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type BatchAssociateResourceErrorBody
```

**Async**

```python
result = await async_client.resources.with_raw_response.batch_associate_resource(
    XAmzTargetFirewallManagementServiceResourcesApi.AWSFMS_20180101_BATCH_ASSOCIATE_RESOURCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type BatchAssociateResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetFirewallManagementServiceResourcesApiOrStr](amazon_firewall_manager/models/enums/x_amz_target_firewall_management_service_resources_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_firewall_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_firewall_manager/core/results.py)&#91;None, [BatchAssociateResourceErrorBody](amazon_firewall_manager/errors/batch_associate_resource_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[BatchAssociateResourceErrorBody](amazon_firewall_manager/errors/batch_associate_resource_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_firewall_manager/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_firewall_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def batch_disassociate_resource(x_amz_target: XAmzTargetBatchDisassociateResourceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, BatchDisassociateResourceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Disassociates resources from a Firewall Manager resource set.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.resources.with_raw_response.batch_disassociate_resource(
    XAmzTargetBatchDisassociateResource.AWSFMS_20180101_BATCH_DISASSOCIATE_RESOURCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type BatchDisassociateResourceErrorBody
```

**Async**

```python
result = await async_client.resources.with_raw_response.batch_disassociate_resource(
    XAmzTargetBatchDisassociateResource.AWSFMS_20180101_BATCH_DISASSOCIATE_RESOURCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type BatchDisassociateResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetBatchDisassociateResourceOrStr](amazon_firewall_manager/models/enums/x_amz_target_batch_disassociate_resource.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_firewall_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_firewall_manager/core/results.py)&#91;None, [BatchDisassociateResourceErrorBody](amazon_firewall_manager/errors/batch_disassociate_resource_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[BatchDisassociateResourceErrorBody](amazon_firewall_manager/errors/batch_disassociate_resource_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_firewall_manager/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_firewall_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_resource_sets(x_amz_target: XAmzTargetListResourceSetsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListResourceSetsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns an array of ResourceSetSummary objects.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.resources.with_raw_response.list_resource_sets(
    XAmzTargetListResourceSets.AWSFMS_20180101_LIST_RESOURCE_SETS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListResourceSetsErrorBody
```

**Async**

```python
result = await async_client.resources.with_raw_response.list_resource_sets(
    XAmzTargetListResourceSets.AWSFMS_20180101_LIST_RESOURCE_SETS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListResourceSetsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListResourceSetsOrStr](amazon_firewall_manager/models/enums/x_amz_target_list_resource_sets.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_firewall_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_firewall_manager/core/results.py)&#91;None, [ListResourceSetsErrorBody](amazon_firewall_manager/errors/list_resource_sets_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListResourceSetsErrorBody](amazon_firewall_manager/errors/list_resource_sets_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_firewall_manager/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_firewall_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_tags_for_resource(x_amz_target: XAmzTargetListTagsForResourceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListTagsForResourceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves the list of tags for the specified Amazon Web Services resource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.resources.with_raw_response.list_tags_for_resource(
    XAmzTargetListTagsForResource.AWSFMS_20180101_LIST_TAGS_FOR_RESOURCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTagsForResourceErrorBody
```

**Async**

```python
result = await async_client.resources.with_raw_response.list_tags_for_resource(
    XAmzTargetListTagsForResource.AWSFMS_20180101_LIST_TAGS_FOR_RESOURCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTagsForResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListTagsForResourceOrStr](amazon_firewall_manager/models/enums/x_amz_target_list_tags_for_resource.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_firewall_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_firewall_manager/core/results.py)&#91;None, [ListTagsForResourceErrorBody](amazon_firewall_manager/errors/list_tags_for_resource_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListTagsForResourceErrorBody](amazon_firewall_manager/errors/list_tags_for_resource_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_firewall_manager/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_firewall_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def put_resource_set(x_amz_target: XAmzTargetPutResourceSetOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, PutResourceSetErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates the resource set. An Firewall Manager resource set defines the resources to import into an Firewall Manager policy from another Amazon Web Services service.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.resources.with_raw_response.put_resource_set(XAmzTargetPutResourceSet.AWSFMS_20180101_PUT_RESOURCE_SET)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutResourceSetErrorBody
```

**Async**

```python
result = await async_client.resources.with_raw_response.put_resource_set(
    XAmzTargetPutResourceSet.AWSFMS_20180101_PUT_RESOURCE_SET
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutResourceSetErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetPutResourceSetOrStr](amazon_firewall_manager/models/enums/x_amz_target_put_resource_set.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_firewall_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_firewall_manager/core/results.py)&#91;None, [PutResourceSetErrorBody](amazon_firewall_manager/errors/put_resource_set_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[PutResourceSetErrorBody](amazon_firewall_manager/errors/put_resource_set_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_firewall_manager/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_firewall_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def tag_resource(x_amz_target: XAmzTargetTagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, TagResourceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Adds one or more tags to an Amazon Web Services resource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.resources.with_raw_response.tag_resource(XAmzTargetTagResource.AWSFMS_20180101_TAG_RESOURCE)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type TagResourceErrorBody
```

**Async**

```python
result = await async_client.resources.with_raw_response.tag_resource(XAmzTargetTagResource.AWSFMS_20180101_TAG_RESOURCE)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type TagResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetTagResourceOrStr](amazon_firewall_manager/models/enums/x_amz_target_tag_resource.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_firewall_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_firewall_manager/core/results.py)&#91;None, [TagResourceErrorBody](amazon_firewall_manager/errors/tag_resource_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[TagResourceErrorBody](amazon_firewall_manager/errors/tag_resource_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_firewall_manager/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_firewall_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def untag_resource(x_amz_target: XAmzTargetUntagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UntagResourceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Removes one or more tags from an Amazon Web Services resource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.resources.with_raw_response.untag_resource(XAmzTargetUntagResource.AWSFMS_20180101_UNTAG_RESOURCE)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UntagResourceErrorBody
```

**Async**

```python
result = await async_client.resources.with_raw_response.untag_resource(
    XAmzTargetUntagResource.AWSFMS_20180101_UNTAG_RESOURCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UntagResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUntagResourceOrStr](amazon_firewall_manager/models/enums/x_amz_target_untag_resource.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_firewall_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_firewall_manager/core/results.py)&#91;None, [UntagResourceErrorBody](amazon_firewall_manager/errors/untag_resource_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UntagResourceErrorBody](amazon_firewall_manager/errors/untag_resource_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_firewall_manager/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_firewall_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

