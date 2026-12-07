<!-- Generated file — do not edit; regenerated with the SDK. -->

# AutomationEventApi — operations

Accessor: `client.automation_event_api` · Source: `amazon_compute_optimizer/apis/automation_event_api.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.automation_event_api.get_automation_event

- **Route**: `POST /#GetAutomationEvent`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_automation_event(x_amz_target: XAmzTargetAwsComputeOptimizerAutomationEventApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetAutomationEventErrorBody]`
- **Error**: `GetAutomationEventErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, 503, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAwsComputeOptimizerAutomationEventApiOrStr` | `amazon_compute_optimizer/models/enums/x_amz_target_aws_compute_optimizer_automation_event_api.py` |
| `GetAutomationEventErrorBody` | `amazon_compute_optimizer/errors/get_automation_event_error.py` |

### client.automation_event_api.list_automation_events

- **Route**: `POST /#ListAutomationEvents`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_automation_events(x_amz_target: XAmzTargetListAutomationEventsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListAutomationEventsErrorBody]`
- **Error**: `ListAutomationEventsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 429, 500, 503, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListAutomationEventsOrStr` | `amazon_compute_optimizer/models/enums/x_amz_target_list_automation_events.py` |
| `ListAutomationEventsErrorBody` | `amazon_compute_optimizer/errors/list_automation_events_error.py` |

### client.automation_event_api.start_automation_event

- **Route**: `POST /#StartAutomationEvent`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def start_automation_event(x_amz_target: XAmzTargetStartAutomationEventOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, StartAutomationEventErrorBody]`
- **Error**: `StartAutomationEventErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 402, 403, 404, 409, 429, 500, 503, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetStartAutomationEventOrStr` | `amazon_compute_optimizer/models/enums/x_amz_target_start_automation_event.py` |
| `StartAutomationEventErrorBody` | `amazon_compute_optimizer/errors/start_automation_event_error.py` |

