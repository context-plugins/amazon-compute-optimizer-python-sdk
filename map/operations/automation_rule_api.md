<!-- Generated file — do not edit; regenerated with the SDK. -->

# AutomationRuleApi — operations

Accessor: `client.automation_rule_api` · Source: `amazon_compute_optimizer/apis/automation_rule_api.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.automation_rule_api.create_automation_rule

- **Route**: `POST /#CreateAutomationRule`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_automation_rule(x_amz_target: XAmzTargetAwsComputeOptimizerAutomationRuleApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateAutomationRuleErrorBody]`
- **Error**: `CreateAutomationRuleErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 402, 403, 404, 409, 429, 500, 503, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAwsComputeOptimizerAutomationRuleApiOrStr` | `amazon_compute_optimizer/models/enums/x_amz_target_aws_compute_optimizer_automation_rule_api.py` |
| `CreateAutomationRuleErrorBody` | `amazon_compute_optimizer/errors/create_automation_rule_error.py` |

### client.automation_rule_api.delete_automation_rule

- **Route**: `POST /#DeleteAutomationRule`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_automation_rule(x_amz_target: XAmzTargetDeleteAutomationRuleOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteAutomationRuleErrorBody]`
- **Error**: `DeleteAutomationRuleErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 409, 429, 500, 503, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteAutomationRuleOrStr` | `amazon_compute_optimizer/models/enums/x_amz_target_delete_automation_rule.py` |
| `DeleteAutomationRuleErrorBody` | `amazon_compute_optimizer/errors/delete_automation_rule_error.py` |

### client.automation_rule_api.get_automation_rule

- **Route**: `POST /#GetAutomationRule`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_automation_rule(x_amz_target: XAmzTargetGetAutomationRuleOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetAutomationRuleErrorBody]`
- **Error**: `GetAutomationRuleErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, 503, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetAutomationRuleOrStr` | `amazon_compute_optimizer/models/enums/x_amz_target_get_automation_rule.py` |
| `GetAutomationRuleErrorBody` | `amazon_compute_optimizer/errors/get_automation_rule_error.py` |

### client.automation_rule_api.list_automation_rules

- **Route**: `POST /#ListAutomationRules`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_automation_rules(x_amz_target: XAmzTargetListAutomationRulesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListAutomationRulesErrorBody]`
- **Error**: `ListAutomationRulesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 429, 500, 503, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListAutomationRulesOrStr` | `amazon_compute_optimizer/models/enums/x_amz_target_list_automation_rules.py` |
| `ListAutomationRulesErrorBody` | `amazon_compute_optimizer/errors/list_automation_rules_error.py` |

### client.automation_rule_api.update_automation_rule

- **Route**: `POST /#UpdateAutomationRule`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_automation_rule(x_amz_target: XAmzTargetUpdateAutomationRuleOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateAutomationRuleErrorBody]`
- **Error**: `UpdateAutomationRuleErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 409, 429, 500, 503, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateAutomationRuleOrStr` | `amazon_compute_optimizer/models/enums/x_amz_target_update_automation_rule.py` |
| `UpdateAutomationRuleErrorBody` | `amazon_compute_optimizer/errors/update_automation_rule_error.py` |

