<!-- Generated file — do not edit; regenerated with the SDK. -->

# Account — operations

Accessor: `client.account` · Source: `amazon_compute_optimizer/apis/account.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.account.associate_accounts

- **Route**: `POST /#AssociateAccounts`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def associate_accounts(x_amz_target: XAmzTargetOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, AssociateAccountsErrorBody]`
- **Error**: `AssociateAccountsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 409, 429, 500, 503, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetOrStr` | `amazon_compute_optimizer/models/enums/x_amz_target.py` |
| `AssociateAccountsErrorBody` | `amazon_compute_optimizer/errors/associate_accounts_error.py` |

### client.account.disassociate_accounts

- **Route**: `POST /#DisassociateAccounts`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def disassociate_accounts(x_amz_target: XAmzTargetDisassociateAccountsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DisassociateAccountsErrorBody]`
- **Error**: `DisassociateAccountsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 409, 429, 500, 503, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDisassociateAccountsOrStr` | `amazon_compute_optimizer/models/enums/x_amz_target_disassociate_accounts.py` |
| `DisassociateAccountsErrorBody` | `amazon_compute_optimizer/errors/disassociate_accounts_error.py` |

### client.account.list_accounts

- **Route**: `POST /#ListAccounts`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_accounts(x_amz_target: XAmzTargetListAccountsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListAccountsErrorBody]`
- **Error**: `ListAccountsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 429, 500, 503, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListAccountsOrStr` | `amazon_compute_optimizer/models/enums/x_amz_target_list_accounts.py` |
| `ListAccountsErrorBody` | `amazon_compute_optimizer/errors/list_accounts_error.py` |

