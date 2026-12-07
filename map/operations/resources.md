<!-- Generated file — do not edit; regenerated with the SDK. -->

# Resources — operations

Accessor: `client.resources` · Source: `amazon_firewall_manager/apis/resources.py` · 7 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.resources.batch_associate_resource

- **Route**: `POST /#BatchAssociateResource`
- **Auth**: `sigv4`
- **Signature**: `def batch_associate_resource(x_amz_target: XAmzTargetFirewallManagementServiceResourcesApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, BatchAssociateResourceErrorBody]`
- **Error**: `BatchAssociateResourceErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetFirewallManagementServiceResourcesApiOrStr` | `amazon_firewall_manager/models/enums/x_amz_target_firewall_management_service_resources_api.py` |
| `BatchAssociateResourceErrorBody` | `amazon_firewall_manager/errors/batch_associate_resource_error.py` |

### client.resources.batch_disassociate_resource

- **Route**: `POST /#BatchDisassociateResource`
- **Auth**: `sigv4`
- **Signature**: `def batch_disassociate_resource(x_amz_target: XAmzTargetBatchDisassociateResourceOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, BatchDisassociateResourceErrorBody]`
- **Error**: `BatchDisassociateResourceErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetBatchDisassociateResourceOrStr` | `amazon_firewall_manager/models/enums/x_amz_target_batch_disassociate_resource.py` |
| `BatchDisassociateResourceErrorBody` | `amazon_firewall_manager/errors/batch_disassociate_resource_error.py` |

### client.resources.list_resource_sets

- **Route**: `POST /#ListResourceSets`
- **Auth**: `sigv4`
- **Signature**: `def list_resource_sets(x_amz_target: XAmzTargetListResourceSetsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListResourceSetsErrorBody]`
- **Error**: `ListResourceSetsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListResourceSetsOrStr` | `amazon_firewall_manager/models/enums/x_amz_target_list_resource_sets.py` |
| `ListResourceSetsErrorBody` | `amazon_firewall_manager/errors/list_resource_sets_error.py` |

### client.resources.list_tags_for_resource

- **Route**: `POST /#ListTagsForResource`
- **Auth**: `sigv4`
- **Signature**: `def list_tags_for_resource(x_amz_target: XAmzTargetListTagsForResourceOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListTagsForResourceErrorBody]`
- **Error**: `ListTagsForResourceErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListTagsForResourceOrStr` | `amazon_firewall_manager/models/enums/x_amz_target_list_tags_for_resource.py` |
| `ListTagsForResourceErrorBody` | `amazon_firewall_manager/errors/list_tags_for_resource_error.py` |

### client.resources.put_resource_set

- **Route**: `POST /#PutResourceSet`
- **Auth**: `sigv4`
- **Signature**: `def put_resource_set(x_amz_target: XAmzTargetPutResourceSetOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, PutResourceSetErrorBody]`
- **Error**: `PutResourceSetErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetPutResourceSetOrStr` | `amazon_firewall_manager/models/enums/x_amz_target_put_resource_set.py` |
| `PutResourceSetErrorBody` | `amazon_firewall_manager/errors/put_resource_set_error.py` |

### client.resources.tag_resource

- **Route**: `POST /#TagResource`
- **Auth**: `sigv4`
- **Signature**: `def tag_resource(x_amz_target: XAmzTargetTagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, TagResourceErrorBody]`
- **Error**: `TagResourceErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetTagResourceOrStr` | `amazon_firewall_manager/models/enums/x_amz_target_tag_resource.py` |
| `TagResourceErrorBody` | `amazon_firewall_manager/errors/tag_resource_error.py` |

### client.resources.untag_resource

- **Route**: `POST /#UntagResource`
- **Auth**: `sigv4`
- **Signature**: `def untag_resource(x_amz_target: XAmzTargetUntagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UntagResourceErrorBody]`
- **Error**: `UntagResourceErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUntagResourceOrStr` | `amazon_firewall_manager/models/enums/x_amz_target_untag_resource.py` |
| `UntagResourceErrorBody` | `amazon_firewall_manager/errors/untag_resource_error.py` |

