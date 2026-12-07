# Raw Reference

**Raw** endpoints, reached through `with_raw_response`, return `ApiResult[T, E]` and never raise for an API error. For the parsed endpoints, see [API Reference](api-reference.md).

> Source: [AmazonComputeOptimizerClient](amazon_compute_optimizer/client.py)

## Account

> Source: [Account](amazon_compute_optimizer/apis/account.py)

<details>
<summary><code>def associate_accounts(x_amz_target: XAmzTargetOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, AssociateAccountsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Associates one or more member accounts with your organization's management account, enabling centralized implementation of optimization actions across those accounts. Once associated, the management account (or a delegated administrator) can apply recommended actions to the member account. When you associate a member account, its organization rule mode is automatically set to "Any allowed," which permits the management account to create Automation rules that automatically apply actions to that account. If the member account has not previously enabled the Automation feature, the association process automatically enables it. Only the management account or a delegated administrator can perform this action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.account.with_raw_response.associate_accounts(
    XAmzTarget.COMPUTE_OPTIMIZER_AUTOMATION_SERVICE_ASSOCIATE_ACCOUNTS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AssociateAccountsErrorBody
```

**Async**

```python
result = await async_client.account.with_raw_response.associate_accounts(
    XAmzTarget.COMPUTE_OPTIMIZER_AUTOMATION_SERVICE_ASSOCIATE_ACCOUNTS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AssociateAccountsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetOrStr](amazon_compute_optimizer/models/enums/x_amz_target.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_compute_optimizer/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_compute_optimizer/core/results.py)&#91;None, [AssociateAccountsErrorBody](amazon_compute_optimizer/errors/associate_accounts_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[AssociateAccountsErrorBody](amazon_compute_optimizer/errors/associate_accounts_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 409, 429, 500, 503 | <code>[RawError](amazon_compute_optimizer/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_compute_optimizer/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def disassociate_accounts(x_amz_target: XAmzTargetDisassociateAccountsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DisassociateAccountsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Disassociates member accounts from your organization's management account, removing centralized automation capabilities. Once disassociated, organization rules no longer apply to the member account, and the management account (or delegated administrator) cannot create Automation rules for that account. Only the management account or a delegated administrator can perform this action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.account.with_raw_response.disassociate_accounts(
    XAmzTargetDisassociateAccounts.COMPUTE_OPTIMIZER_AUTOMATION_SERVICE_DISASSOCIATE_ACCOUNTS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DisassociateAccountsErrorBody
```

**Async**

```python
result = await async_client.account.with_raw_response.disassociate_accounts(
    XAmzTargetDisassociateAccounts.COMPUTE_OPTIMIZER_AUTOMATION_SERVICE_DISASSOCIATE_ACCOUNTS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DisassociateAccountsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDisassociateAccountsOrStr](amazon_compute_optimizer/models/enums/x_amz_target_disassociate_accounts.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_compute_optimizer/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_compute_optimizer/core/results.py)&#91;None, [DisassociateAccountsErrorBody](amazon_compute_optimizer/errors/disassociate_accounts_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DisassociateAccountsErrorBody](amazon_compute_optimizer/errors/disassociate_accounts_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 409, 429, 500, 503 | <code>[RawError](amazon_compute_optimizer/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_compute_optimizer/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_accounts(x_amz_target: XAmzTargetListAccountsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListAccountsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the accounts in your organization that are enrolled in Compute Optimizer and whether they have enabled Automation. Only the management account or a delegated administrator can perform this action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.account.with_raw_response.list_accounts(
    XAmzTargetListAccounts.COMPUTE_OPTIMIZER_AUTOMATION_SERVICE_LIST_ACCOUNTS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListAccountsErrorBody
```

**Async**

```python
result = await async_client.account.with_raw_response.list_accounts(
    XAmzTargetListAccounts.COMPUTE_OPTIMIZER_AUTOMATION_SERVICE_LIST_ACCOUNTS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListAccountsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListAccountsOrStr](amazon_compute_optimizer/models/enums/x_amz_target_list_accounts.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_compute_optimizer/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_compute_optimizer/core/results.py)&#91;None, [ListAccountsErrorBody](amazon_compute_optimizer/errors/list_accounts_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListAccountsErrorBody](amazon_compute_optimizer/errors/list_accounts_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 429, 500, 503 | <code>[RawError](amazon_compute_optimizer/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_compute_optimizer/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## AutomationEventApi

> Source: [AutomationEventApi](amazon_compute_optimizer/apis/automation_event_api.py)

<details>
<summary><code>def get_automation_event(x_amz_target: XAmzTargetAwsComputeOptimizerAutomationEventApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetAutomationEventErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves details about a specific automation event.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.automation_event_api.with_raw_response.get_automation_event(
    XAmzTargetAwsComputeOptimizerAutomationEventApi.COMPUTE_OPTIMIZER_AUTOMATION_SERVICE_GET_AUTOMATION_EVENT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetAutomationEventErrorBody
```

**Async**

```python
result = await async_client.automation_event_api.with_raw_response.get_automation_event(
    XAmzTargetAwsComputeOptimizerAutomationEventApi.COMPUTE_OPTIMIZER_AUTOMATION_SERVICE_GET_AUTOMATION_EVENT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetAutomationEventErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAwsComputeOptimizerAutomationEventApiOrStr](amazon_compute_optimizer/models/enums/x_amz_target_aws_compute_optimizer_automation_event_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_compute_optimizer/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_compute_optimizer/core/results.py)&#91;None, [GetAutomationEventErrorBody](amazon_compute_optimizer/errors/get_automation_event_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetAutomationEventErrorBody](amazon_compute_optimizer/errors/get_automation_event_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500, 503 | <code>[RawError](amazon_compute_optimizer/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_compute_optimizer/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_automation_events(x_amz_target: XAmzTargetListAutomationEventsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListAutomationEventsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists automation events based on specified filters. You can retrieve events that were created within the past year.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.automation_event_api.with_raw_response.list_automation_events(
    XAmzTargetListAutomationEvents.COMPUTE_OPTIMIZER_AUTOMATION_SERVICE_LIST_AUTOMATION_EVENTS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListAutomationEventsErrorBody
```

**Async**

```python
result = await async_client.automation_event_api.with_raw_response.list_automation_events(
    XAmzTargetListAutomationEvents.COMPUTE_OPTIMIZER_AUTOMATION_SERVICE_LIST_AUTOMATION_EVENTS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListAutomationEventsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListAutomationEventsOrStr](amazon_compute_optimizer/models/enums/x_amz_target_list_automation_events.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_compute_optimizer/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_compute_optimizer/core/results.py)&#91;None, [ListAutomationEventsErrorBody](amazon_compute_optimizer/errors/list_automation_events_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListAutomationEventsErrorBody](amazon_compute_optimizer/errors/list_automation_events_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 429, 500, 503 | <code>[RawError](amazon_compute_optimizer/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_compute_optimizer/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def start_automation_event(x_amz_target: XAmzTargetStartAutomationEventOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, StartAutomationEventErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Initiates a one-time, on-demand automation for the specified recommended action. Management accounts and delegated administrators can only initiate recommended actions for associated member accounts. You can associate a member account using AssociateAccounts.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.automation_event_api.with_raw_response.start_automation_event(
    XAmzTargetStartAutomationEvent.COMPUTE_OPTIMIZER_AUTOMATION_SERVICE_START_AUTOMATION_EVENT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartAutomationEventErrorBody
```

**Async**

```python
result = await async_client.automation_event_api.with_raw_response.start_automation_event(
    XAmzTargetStartAutomationEvent.COMPUTE_OPTIMIZER_AUTOMATION_SERVICE_START_AUTOMATION_EVENT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartAutomationEventErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetStartAutomationEventOrStr](amazon_compute_optimizer/models/enums/x_amz_target_start_automation_event.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_compute_optimizer/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_compute_optimizer/core/results.py)&#91;None, [StartAutomationEventErrorBody](amazon_compute_optimizer/errors/start_automation_event_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[StartAutomationEventErrorBody](amazon_compute_optimizer/errors/start_automation_event_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 402, 403, 404, 409, 429, 500, 503 | <code>[RawError](amazon_compute_optimizer/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_compute_optimizer/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## AutomationRuleApi

> Source: [AutomationRuleApi](amazon_compute_optimizer/apis/automation_rule_api.py)

<details>
<summary><code>def create_automation_rule(x_amz_target: XAmzTargetAwsComputeOptimizerAutomationRuleApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateAutomationRuleErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a new automation rule to apply recommended actions to resources based on specified criteria.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.automation_rule_api.with_raw_response.create_automation_rule(
    XAmzTargetAwsComputeOptimizerAutomationRuleApi.COMPUTE_OPTIMIZER_AUTOMATION_SERVICE_CREATE_AUTOMATION_RULE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateAutomationRuleErrorBody
```

**Async**

```python
result = await async_client.automation_rule_api.with_raw_response.create_automation_rule(
    XAmzTargetAwsComputeOptimizerAutomationRuleApi.COMPUTE_OPTIMIZER_AUTOMATION_SERVICE_CREATE_AUTOMATION_RULE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateAutomationRuleErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAwsComputeOptimizerAutomationRuleApiOrStr](amazon_compute_optimizer/models/enums/x_amz_target_aws_compute_optimizer_automation_rule_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_compute_optimizer/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_compute_optimizer/core/results.py)&#91;None, [CreateAutomationRuleErrorBody](amazon_compute_optimizer/errors/create_automation_rule_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateAutomationRuleErrorBody](amazon_compute_optimizer/errors/create_automation_rule_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 402, 403, 404, 409, 429, 500, 503 | <code>[RawError](amazon_compute_optimizer/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_compute_optimizer/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_automation_rule(x_amz_target: XAmzTargetDeleteAutomationRuleOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteAutomationRuleErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes an existing automation rule.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.automation_rule_api.with_raw_response.delete_automation_rule(
    XAmzTargetDeleteAutomationRule.COMPUTE_OPTIMIZER_AUTOMATION_SERVICE_DELETE_AUTOMATION_RULE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteAutomationRuleErrorBody
```

**Async**

```python
result = await async_client.automation_rule_api.with_raw_response.delete_automation_rule(
    XAmzTargetDeleteAutomationRule.COMPUTE_OPTIMIZER_AUTOMATION_SERVICE_DELETE_AUTOMATION_RULE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteAutomationRuleErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteAutomationRuleOrStr](amazon_compute_optimizer/models/enums/x_amz_target_delete_automation_rule.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_compute_optimizer/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_compute_optimizer/core/results.py)&#91;None, [DeleteAutomationRuleErrorBody](amazon_compute_optimizer/errors/delete_automation_rule_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteAutomationRuleErrorBody](amazon_compute_optimizer/errors/delete_automation_rule_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 409, 429, 500, 503 | <code>[RawError](amazon_compute_optimizer/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_compute_optimizer/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_automation_rule(x_amz_target: XAmzTargetGetAutomationRuleOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetAutomationRuleErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves details about a specific automation rule.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.automation_rule_api.with_raw_response.get_automation_rule(
    XAmzTargetGetAutomationRule.COMPUTE_OPTIMIZER_AUTOMATION_SERVICE_GET_AUTOMATION_RULE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetAutomationRuleErrorBody
```

**Async**

```python
result = await async_client.automation_rule_api.with_raw_response.get_automation_rule(
    XAmzTargetGetAutomationRule.COMPUTE_OPTIMIZER_AUTOMATION_SERVICE_GET_AUTOMATION_RULE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetAutomationRuleErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetAutomationRuleOrStr](amazon_compute_optimizer/models/enums/x_amz_target_get_automation_rule.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_compute_optimizer/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_compute_optimizer/core/results.py)&#91;None, [GetAutomationRuleErrorBody](amazon_compute_optimizer/errors/get_automation_rule_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetAutomationRuleErrorBody](amazon_compute_optimizer/errors/get_automation_rule_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500, 503 | <code>[RawError](amazon_compute_optimizer/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_compute_optimizer/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_automation_rules(x_amz_target: XAmzTargetListAutomationRulesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListAutomationRulesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the automation rules that match specified filters.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.automation_rule_api.with_raw_response.list_automation_rules(
    XAmzTargetListAutomationRules.COMPUTE_OPTIMIZER_AUTOMATION_SERVICE_LIST_AUTOMATION_RULES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListAutomationRulesErrorBody
```

**Async**

```python
result = await async_client.automation_rule_api.with_raw_response.list_automation_rules(
    XAmzTargetListAutomationRules.COMPUTE_OPTIMIZER_AUTOMATION_SERVICE_LIST_AUTOMATION_RULES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListAutomationRulesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListAutomationRulesOrStr](amazon_compute_optimizer/models/enums/x_amz_target_list_automation_rules.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_compute_optimizer/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_compute_optimizer/core/results.py)&#91;None, [ListAutomationRulesErrorBody](amazon_compute_optimizer/errors/list_automation_rules_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListAutomationRulesErrorBody](amazon_compute_optimizer/errors/list_automation_rules_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 429, 500, 503 | <code>[RawError](amazon_compute_optimizer/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_compute_optimizer/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_automation_rule(x_amz_target: XAmzTargetUpdateAutomationRuleOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateAutomationRuleErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates an existing automation rule.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.automation_rule_api.with_raw_response.update_automation_rule(
    XAmzTargetUpdateAutomationRule.COMPUTE_OPTIMIZER_AUTOMATION_SERVICE_UPDATE_AUTOMATION_RULE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateAutomationRuleErrorBody
```

**Async**

```python
result = await async_client.automation_rule_api.with_raw_response.update_automation_rule(
    XAmzTargetUpdateAutomationRule.COMPUTE_OPTIMIZER_AUTOMATION_SERVICE_UPDATE_AUTOMATION_RULE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateAutomationRuleErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateAutomationRuleOrStr](amazon_compute_optimizer/models/enums/x_amz_target_update_automation_rule.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_compute_optimizer/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_compute_optimizer/core/results.py)&#91;None, [UpdateAutomationRuleErrorBody](amazon_compute_optimizer/errors/update_automation_rule_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateAutomationRuleErrorBody](amazon_compute_optimizer/errors/update_automation_rule_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 409, 429, 500, 503 | <code>[RawError](amazon_compute_optimizer/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_compute_optimizer/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## AwsComputeOptimizer

> Source: [AwsComputeOptimizer](amazon_compute_optimizer/apis/aws_compute_optimizer.py)

<details>
<summary><code>def delete_recommendation_preferences(x_amz_target: XAmzTargetAwsComputeOptimizerAwsComputeOptimizerApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteRecommendationPreferencesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a recommendation preference, such as enhanced infrastructure metrics. For more information, see Activating enhanced infrastructure metrics in the Compute Optimizer User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_compute_optimizer.with_raw_response.delete_recommendation_preferences(
    XAmzTargetAwsComputeOptimizerAwsComputeOptimizerApi.COMPUTE_OPTIMIZER_SERVICE_DELETE_RECOMMENDATION_PREFERENCES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteRecommendationPreferencesErrorBody
```

**Async**

```python
result = await async_client.aws_compute_optimizer.with_raw_response.delete_recommendation_preferences(
    XAmzTargetAwsComputeOptimizerAwsComputeOptimizerApi.COMPUTE_OPTIMIZER_SERVICE_DELETE_RECOMMENDATION_PREFERENCES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteRecommendationPreferencesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAwsComputeOptimizerAwsComputeOptimizerApiOrStr](amazon_compute_optimizer/models/enums/x_amz_target_aws_compute_optimizer_aws_compute_optimizer_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_compute_optimizer/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_compute_optimizer/core/results.py)&#91;None, [DeleteRecommendationPreferencesErrorBody](amazon_compute_optimizer/errors/delete_recommendation_preferences_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteRecommendationPreferencesErrorBody](amazon_compute_optimizer/errors/delete_recommendation_preferences_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500, 503 | <code>[RawError](amazon_compute_optimizer/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_compute_optimizer/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_recommendation_export_jobs(x_amz_target: XAmzTargetDescribeRecommendationExportJobsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeRecommendationExportJobsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Describes recommendation export jobs created in the last seven days. Use the ExportAutoScalingGroupRecommendations or ExportEC2InstanceRecommendations actions to request an export of your recommendations. Then use the DescribeRecommendationExportJobs action to view your export jobs.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_compute_optimizer.with_raw_response.describe_recommendation_export_jobs(
    XAmzTargetDescribeRecommendationExportJobs.COMPUTE_OPTIMIZER_SERVICE_DESCRIBE_RECOMMENDATION_EXPORT_JOBS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeRecommendationExportJobsErrorBody
```

**Async**

```python
result = await async_client.aws_compute_optimizer.with_raw_response.describe_recommendation_export_jobs(
    XAmzTargetDescribeRecommendationExportJobs.COMPUTE_OPTIMIZER_SERVICE_DESCRIBE_RECOMMENDATION_EXPORT_JOBS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeRecommendationExportJobsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeRecommendationExportJobsOrStr](amazon_compute_optimizer/models/enums/x_amz_target_describe_recommendation_export_jobs.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_compute_optimizer/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_compute_optimizer/core/results.py)&#91;None, [DescribeRecommendationExportJobsErrorBody](amazon_compute_optimizer/errors/describe_recommendation_export_jobs_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeRecommendationExportJobsErrorBody](amazon_compute_optimizer/errors/describe_recommendation_export_jobs_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500, 503 | <code>[RawError](amazon_compute_optimizer/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_compute_optimizer/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def export_auto_scaling_group_recommendations(x_amz_target: XAmzTargetExportAutoScalingGroupRecommendationsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ExportAutoScalingGroupRecommendationsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Exports optimization recommendations for Auto Scaling groups. Recommendations are exported in a comma-separated values (.csv) file, and its metadata in a JavaScript Object Notation (JSON) (.json) file, to an existing Amazon Simple Storage Service (Amazon S3) bucket that you specify. For more information, see Exporting Recommendations in the Compute Optimizer User Guide. You can have only one Auto Scaling group export job in progress per Amazon Web Services Region.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_compute_optimizer.with_raw_response.export_auto_scaling_group_recommendations(
    XAmzTargetExportAutoScalingGroupRecommendations.COMPUTE_OPTIMIZER_SERVICE_EXPORT_AUTO_SCALING_GROUP_RECOMMENDATIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ExportAutoScalingGroupRecommendationsErrorBody
```

**Async**

```python
result = await async_client.aws_compute_optimizer.with_raw_response.export_auto_scaling_group_recommendations(
    XAmzTargetExportAutoScalingGroupRecommendations.COMPUTE_OPTIMIZER_SERVICE_EXPORT_AUTO_SCALING_GROUP_RECOMMENDATIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ExportAutoScalingGroupRecommendationsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetExportAutoScalingGroupRecommendationsOrStr](amazon_compute_optimizer/models/enums/x_amz_target_export_auto_scaling_group_recommendations.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_compute_optimizer/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_compute_optimizer/core/results.py)&#91;None, [ExportAutoScalingGroupRecommendationsErrorBody](amazon_compute_optimizer/errors/export_auto_scaling_group_recommendations_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ExportAutoScalingGroupRecommendationsErrorBody](amazon_compute_optimizer/errors/export_auto_scaling_group_recommendations_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 429, 500, 503 | <code>[RawError](amazon_compute_optimizer/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_compute_optimizer/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def export_ebs_volume_recommendations(x_amz_target: XAmzTargetExportEbsVolumeRecommendationsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ExportEbsVolumeRecommendationsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Exports optimization recommendations for Amazon EBS volumes. Recommendations are exported in a comma-separated values (.csv) file, and its metadata in a JavaScript Object Notation (JSON) (.json) file, to an existing Amazon Simple Storage Service (Amazon S3) bucket that you specify. For more information, see Exporting Recommendations in the Compute Optimizer User Guide. You can have only one Amazon EBS volume export job in progress per Amazon Web Services Region.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_compute_optimizer.with_raw_response.export_ebs_volume_recommendations(
    XAmzTargetExportEbsVolumeRecommendations.COMPUTE_OPTIMIZER_SERVICE_EXPORT_EBS_VOLUME_RECOMMENDATIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ExportEbsVolumeRecommendationsErrorBody
```

**Async**

```python
result = await async_client.aws_compute_optimizer.with_raw_response.export_ebs_volume_recommendations(
    XAmzTargetExportEbsVolumeRecommendations.COMPUTE_OPTIMIZER_SERVICE_EXPORT_EBS_VOLUME_RECOMMENDATIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ExportEbsVolumeRecommendationsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetExportEbsVolumeRecommendationsOrStr](amazon_compute_optimizer/models/enums/x_amz_target_export_ebs_volume_recommendations.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_compute_optimizer/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_compute_optimizer/core/results.py)&#91;None, [ExportEbsVolumeRecommendationsErrorBody](amazon_compute_optimizer/errors/export_ebs_volume_recommendations_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ExportEbsVolumeRecommendationsErrorBody](amazon_compute_optimizer/errors/export_ebs_volume_recommendations_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 429, 500, 503 | <code>[RawError](amazon_compute_optimizer/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_compute_optimizer/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def export_ec2_instance_recommendations(x_amz_target: XAmzTargetExportEc2InstanceRecommendationsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ExportEc2InstanceRecommendationsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Exports optimization recommendations for Amazon EC2 instances. Recommendations are exported in a comma-separated values (.csv) file, and its metadata in a JavaScript Object Notation (JSON) (.json) file, to an existing Amazon Simple Storage Service (Amazon S3) bucket that you specify. For more information, see Exporting Recommendations in the Compute Optimizer User Guide. You can have only one Amazon EC2 instance export job in progress per Amazon Web Services Region.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_compute_optimizer.with_raw_response.export_ec2_instance_recommendations(
    XAmzTargetExportEc2InstanceRecommendations.COMPUTE_OPTIMIZER_SERVICE_EXPORT_EC2_INSTANCE_RECOMMENDATIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ExportEc2InstanceRecommendationsErrorBody
```

**Async**

```python
result = await async_client.aws_compute_optimizer.with_raw_response.export_ec2_instance_recommendations(
    XAmzTargetExportEc2InstanceRecommendations.COMPUTE_OPTIMIZER_SERVICE_EXPORT_EC2_INSTANCE_RECOMMENDATIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ExportEc2InstanceRecommendationsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetExportEc2InstanceRecommendationsOrStr](amazon_compute_optimizer/models/enums/x_amz_target_export_ec2_instance_recommendations.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_compute_optimizer/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_compute_optimizer/core/results.py)&#91;None, [ExportEc2InstanceRecommendationsErrorBody](amazon_compute_optimizer/errors/export_ec2_instance_recommendations_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ExportEc2InstanceRecommendationsErrorBody](amazon_compute_optimizer/errors/export_ec2_instance_recommendations_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 429, 500, 503 | <code>[RawError](amazon_compute_optimizer/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_compute_optimizer/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def export_ecs_service_recommendations(x_amz_target: XAmzTargetExportEcsServiceRecommendationsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ExportEcsServiceRecommendationsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Exports optimization recommendations for Amazon ECS services on Fargate. Recommendations are exported in a CSV file, and its metadata in a JSON file, to an existing Amazon Simple Storage Service (Amazon S3) bucket that you specify. For more information, see Exporting Recommendations in the Compute Optimizer User Guide. You can only have one Amazon ECS service export job in progress per Amazon Web Services Region.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_compute_optimizer.with_raw_response.export_ecs_service_recommendations(
    XAmzTargetExportEcsServiceRecommendations.COMPUTE_OPTIMIZER_SERVICE_EXPORT_ECS_SERVICE_RECOMMENDATIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ExportEcsServiceRecommendationsErrorBody
```

**Async**

```python
result = await async_client.aws_compute_optimizer.with_raw_response.export_ecs_service_recommendations(
    XAmzTargetExportEcsServiceRecommendations.COMPUTE_OPTIMIZER_SERVICE_EXPORT_ECS_SERVICE_RECOMMENDATIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ExportEcsServiceRecommendationsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetExportEcsServiceRecommendationsOrStr](amazon_compute_optimizer/models/enums/x_amz_target_export_ecs_service_recommendations.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_compute_optimizer/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_compute_optimizer/core/results.py)&#91;None, [ExportEcsServiceRecommendationsErrorBody](amazon_compute_optimizer/errors/export_ecs_service_recommendations_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ExportEcsServiceRecommendationsErrorBody](amazon_compute_optimizer/errors/export_ecs_service_recommendations_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 429, 500, 503 | <code>[RawError](amazon_compute_optimizer/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_compute_optimizer/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def export_lambda_function_recommendations(x_amz_target: XAmzTargetExportLambdaFunctionRecommendationsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ExportLambdaFunctionRecommendationsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Exports optimization recommendations for Lambda functions. Recommendations are exported in a comma-separated values (.csv) file, and its metadata in a JavaScript Object Notation (JSON) (.json) file, to an existing Amazon Simple Storage Service (Amazon S3) bucket that you specify. For more information, see Exporting Recommendations in the Compute Optimizer User Guide. You can have only one Lambda function export job in progress per Amazon Web Services Region.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_compute_optimizer.with_raw_response.export_lambda_function_recommendations(
    XAmzTargetExportLambdaFunctionRecommendations.COMPUTE_OPTIMIZER_SERVICE_EXPORT_LAMBDA_FUNCTION_RECOMMENDATIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ExportLambdaFunctionRecommendationsErrorBody
```

**Async**

```python
result = await async_client.aws_compute_optimizer.with_raw_response.export_lambda_function_recommendations(
    XAmzTargetExportLambdaFunctionRecommendations.COMPUTE_OPTIMIZER_SERVICE_EXPORT_LAMBDA_FUNCTION_RECOMMENDATIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ExportLambdaFunctionRecommendationsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetExportLambdaFunctionRecommendationsOrStr](amazon_compute_optimizer/models/enums/x_amz_target_export_lambda_function_recommendations.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_compute_optimizer/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_compute_optimizer/core/results.py)&#91;None, [ExportLambdaFunctionRecommendationsErrorBody](amazon_compute_optimizer/errors/export_lambda_function_recommendations_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ExportLambdaFunctionRecommendationsErrorBody](amazon_compute_optimizer/errors/export_lambda_function_recommendations_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 429, 500, 503 | <code>[RawError](amazon_compute_optimizer/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_compute_optimizer/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_auto_scaling_group_recommendations(x_amz_target: XAmzTargetGetAutoScalingGroupRecommendationsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetAutoScalingGroupRecommendationsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns Auto Scaling group recommendations. Compute Optimizer generates recommendations for Amazon EC2 Auto Scaling groups that meet a specific set of requirements. For more information, see the Supported resources and requirements in the Compute Optimizer User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_compute_optimizer.with_raw_response.get_auto_scaling_group_recommendations(
    XAmzTargetGetAutoScalingGroupRecommendations.COMPUTE_OPTIMIZER_SERVICE_GET_AUTO_SCALING_GROUP_RECOMMENDATIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetAutoScalingGroupRecommendationsErrorBody
```

**Async**

```python
result = await async_client.aws_compute_optimizer.with_raw_response.get_auto_scaling_group_recommendations(
    XAmzTargetGetAutoScalingGroupRecommendations.COMPUTE_OPTIMIZER_SERVICE_GET_AUTO_SCALING_GROUP_RECOMMENDATIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetAutoScalingGroupRecommendationsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetAutoScalingGroupRecommendationsOrStr](amazon_compute_optimizer/models/enums/x_amz_target_get_auto_scaling_group_recommendations.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_compute_optimizer/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_compute_optimizer/core/results.py)&#91;None, [GetAutoScalingGroupRecommendationsErrorBody](amazon_compute_optimizer/errors/get_auto_scaling_group_recommendations_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetAutoScalingGroupRecommendationsErrorBody](amazon_compute_optimizer/errors/get_auto_scaling_group_recommendations_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500, 503 | <code>[RawError](amazon_compute_optimizer/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_compute_optimizer/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_ebs_volume_recommendations(x_amz_target: XAmzTargetGetEbsVolumeRecommendationsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetEbsVolumeRecommendationsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns Amazon Elastic Block Store (Amazon EBS) volume recommendations. Compute Optimizer generates recommendations for Amazon EBS volumes that meet a specific set of requirements. For more information, see the Supported resources and requirements in the Compute Optimizer User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_compute_optimizer.with_raw_response.get_ebs_volume_recommendations(
    XAmzTargetGetEbsVolumeRecommendations.COMPUTE_OPTIMIZER_SERVICE_GET_EBS_VOLUME_RECOMMENDATIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetEbsVolumeRecommendationsErrorBody
```

**Async**

```python
result = await async_client.aws_compute_optimizer.with_raw_response.get_ebs_volume_recommendations(
    XAmzTargetGetEbsVolumeRecommendations.COMPUTE_OPTIMIZER_SERVICE_GET_EBS_VOLUME_RECOMMENDATIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetEbsVolumeRecommendationsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetEbsVolumeRecommendationsOrStr](amazon_compute_optimizer/models/enums/x_amz_target_get_ebs_volume_recommendations.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_compute_optimizer/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_compute_optimizer/core/results.py)&#91;None, [GetEbsVolumeRecommendationsErrorBody](amazon_compute_optimizer/errors/get_ebs_volume_recommendations_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetEbsVolumeRecommendationsErrorBody](amazon_compute_optimizer/errors/get_ebs_volume_recommendations_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500, 503 | <code>[RawError](amazon_compute_optimizer/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_compute_optimizer/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_ec2_instance_recommendations(x_amz_target: XAmzTargetGetEc2InstanceRecommendationsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetEc2InstanceRecommendationsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns Amazon EC2 instance recommendations. Compute Optimizer generates recommendations for Amazon Elastic Compute Cloud (Amazon EC2) instances that meet a specific set of requirements. For more information, see the Supported resources and requirements in the Compute Optimizer User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_compute_optimizer.with_raw_response.get_ec2_instance_recommendations(
    XAmzTargetGetEc2InstanceRecommendations.COMPUTE_OPTIMIZER_SERVICE_GET_EC2_INSTANCE_RECOMMENDATIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetEc2InstanceRecommendationsErrorBody
```

**Async**

```python
result = await async_client.aws_compute_optimizer.with_raw_response.get_ec2_instance_recommendations(
    XAmzTargetGetEc2InstanceRecommendations.COMPUTE_OPTIMIZER_SERVICE_GET_EC2_INSTANCE_RECOMMENDATIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetEc2InstanceRecommendationsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetEc2InstanceRecommendationsOrStr](amazon_compute_optimizer/models/enums/x_amz_target_get_ec2_instance_recommendations.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_compute_optimizer/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_compute_optimizer/core/results.py)&#91;None, [GetEc2InstanceRecommendationsErrorBody](amazon_compute_optimizer/errors/get_ec2_instance_recommendations_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetEc2InstanceRecommendationsErrorBody](amazon_compute_optimizer/errors/get_ec2_instance_recommendations_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500, 503 | <code>[RawError](amazon_compute_optimizer/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_compute_optimizer/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_ec2_recommendation_projected_metrics(x_amz_target: XAmzTargetGetEc2RecommendationProjectedMetricsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetEc2RecommendationProjectedMetricsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the projected utilization metrics of Amazon EC2 instance recommendations. The Cpu and Memory metrics are the only projected utilization metrics returned when you run this action. Additionally, the Memory metric is returned only for resources that have the unified CloudWatch agent installed on them. For more information, see Enabling Memory Utilization with the CloudWatch Agent.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_compute_optimizer.with_raw_response.get_ec2_recommendation_projected_metrics(
    XAmzTargetGetEc2RecommendationProjectedMetrics.COMPUTE_OPTIMIZER_SERVICE_GET_EC2_RECOMMENDATION_PROJECTED_METRICS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetEc2RecommendationProjectedMetricsErrorBody
```

**Async**

```python
result = await async_client.aws_compute_optimizer.with_raw_response.get_ec2_recommendation_projected_metrics(
    XAmzTargetGetEc2RecommendationProjectedMetrics.COMPUTE_OPTIMIZER_SERVICE_GET_EC2_RECOMMENDATION_PROJECTED_METRICS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetEc2RecommendationProjectedMetricsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetEc2RecommendationProjectedMetricsOrStr](amazon_compute_optimizer/models/enums/x_amz_target_get_ec2_recommendation_projected_metrics.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_compute_optimizer/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_compute_optimizer/core/results.py)&#91;None, [GetEc2RecommendationProjectedMetricsErrorBody](amazon_compute_optimizer/errors/get_ec2_recommendation_projected_metrics_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetEc2RecommendationProjectedMetricsErrorBody](amazon_compute_optimizer/errors/get_ec2_recommendation_projected_metrics_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500, 503 | <code>[RawError](amazon_compute_optimizer/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_compute_optimizer/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_ecs_service_recommendation_projected_metrics(x_amz_target: XAmzTargetGetEcsServiceRecommendationProjectedMetricsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetEcsServiceRecommendationProjectedMetricsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the projected metrics of Amazon ECS service recommendations.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_compute_optimizer.with_raw_response.get_ecs_service_recommendation_projected_metrics(
    XAmzTargetGetEcsServiceRecommendationProjectedMetrics.COMPUTE_OPTIMIZER_SERVICE_GET_ECS_SERVICE_RECOMMENDATION_PROJECTED_METRICS,
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetEcsServiceRecommendationProjectedMetricsErrorBody
```

**Async**

```python
result = await async_client.aws_compute_optimizer.with_raw_response.get_ecs_service_recommendation_projected_metrics(
    XAmzTargetGetEcsServiceRecommendationProjectedMetrics.COMPUTE_OPTIMIZER_SERVICE_GET_ECS_SERVICE_RECOMMENDATION_PROJECTED_METRICS,
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetEcsServiceRecommendationProjectedMetricsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetEcsServiceRecommendationProjectedMetricsOrStr](amazon_compute_optimizer/models/enums/x_amz_target_get_ecs_service_recommendation_projected_metrics.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_compute_optimizer/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_compute_optimizer/core/results.py)&#91;None, [GetEcsServiceRecommendationProjectedMetricsErrorBody](amazon_compute_optimizer/errors/get_ecs_service_recommendation_projected_metrics_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetEcsServiceRecommendationProjectedMetricsErrorBody](amazon_compute_optimizer/errors/get_ecs_service_recommendation_projected_metrics_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500, 503 | <code>[RawError](amazon_compute_optimizer/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_compute_optimizer/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_ecs_service_recommendations(x_amz_target: XAmzTargetGetEcsServiceRecommendationsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetEcsServiceRecommendationsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns Amazon ECS service recommendations. Compute Optimizer generates recommendations for Amazon ECS services on Fargate that meet a specific set of requirements. For more information, see the Supported resources and requirements in the Compute Optimizer User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_compute_optimizer.with_raw_response.get_ecs_service_recommendations(
    XAmzTargetGetEcsServiceRecommendations.COMPUTE_OPTIMIZER_SERVICE_GET_ECS_SERVICE_RECOMMENDATIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetEcsServiceRecommendationsErrorBody
```

**Async**

```python
result = await async_client.aws_compute_optimizer.with_raw_response.get_ecs_service_recommendations(
    XAmzTargetGetEcsServiceRecommendations.COMPUTE_OPTIMIZER_SERVICE_GET_ECS_SERVICE_RECOMMENDATIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetEcsServiceRecommendationsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetEcsServiceRecommendationsOrStr](amazon_compute_optimizer/models/enums/x_amz_target_get_ecs_service_recommendations.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_compute_optimizer/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_compute_optimizer/core/results.py)&#91;None, [GetEcsServiceRecommendationsErrorBody](amazon_compute_optimizer/errors/get_ecs_service_recommendations_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetEcsServiceRecommendationsErrorBody](amazon_compute_optimizer/errors/get_ecs_service_recommendations_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500, 503 | <code>[RawError](amazon_compute_optimizer/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_compute_optimizer/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_effective_recommendation_preferences(x_amz_target: XAmzTargetGetEffectiveRecommendationPreferencesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetEffectiveRecommendationPreferencesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the recommendation preferences that are in effect for a given resource, such as enhanced infrastructure metrics. Considers all applicable preferences that you might have set at the resource, account, and organization level. When you create a recommendation preference, you can set its status to Active or Inactive. Use this action to view the recommendation preferences that are in effect, or Active.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_compute_optimizer.with_raw_response.get_effective_recommendation_preferences(
    XAmzTargetGetEffectiveRecommendationPreferences.COMPUTE_OPTIMIZER_SERVICE_GET_EFFECTIVE_RECOMMENDATION_PREFERENCES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetEffectiveRecommendationPreferencesErrorBody
```

**Async**

```python
result = await async_client.aws_compute_optimizer.with_raw_response.get_effective_recommendation_preferences(
    XAmzTargetGetEffectiveRecommendationPreferences.COMPUTE_OPTIMIZER_SERVICE_GET_EFFECTIVE_RECOMMENDATION_PREFERENCES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetEffectiveRecommendationPreferencesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetEffectiveRecommendationPreferencesOrStr](amazon_compute_optimizer/models/enums/x_amz_target_get_effective_recommendation_preferences.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_compute_optimizer/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_compute_optimizer/core/results.py)&#91;None, [GetEffectiveRecommendationPreferencesErrorBody](amazon_compute_optimizer/errors/get_effective_recommendation_preferences_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetEffectiveRecommendationPreferencesErrorBody](amazon_compute_optimizer/errors/get_effective_recommendation_preferences_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500, 503 | <code>[RawError](amazon_compute_optimizer/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_compute_optimizer/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_enrollment_status(x_amz_target: XAmzTargetGetEnrollmentStatusOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetEnrollmentStatusErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the enrollment (opt in) status of an account to the Compute Optimizer service. If the account is the management account of an organization, this action also confirms the enrollment status of member accounts of the organization. Use the GetEnrollmentStatusesForOrganization action to get detailed information about the enrollment status of member accounts of an organization.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_compute_optimizer.with_raw_response.get_enrollment_status(
    XAmzTargetGetEnrollmentStatus.COMPUTE_OPTIMIZER_SERVICE_GET_ENROLLMENT_STATUS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetEnrollmentStatusErrorBody
```

**Async**

```python
result = await async_client.aws_compute_optimizer.with_raw_response.get_enrollment_status(
    XAmzTargetGetEnrollmentStatus.COMPUTE_OPTIMIZER_SERVICE_GET_ENROLLMENT_STATUS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetEnrollmentStatusErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetEnrollmentStatusOrStr](amazon_compute_optimizer/models/enums/x_amz_target_get_enrollment_status.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_compute_optimizer/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_compute_optimizer/core/results.py)&#91;None, [GetEnrollmentStatusErrorBody](amazon_compute_optimizer/errors/get_enrollment_status_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetEnrollmentStatusErrorBody](amazon_compute_optimizer/errors/get_enrollment_status_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 429, 500, 503 | <code>[RawError](amazon_compute_optimizer/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_compute_optimizer/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_enrollment_statuses_for_organization(x_amz_target: XAmzTargetGetEnrollmentStatusesForOrganizationOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetEnrollmentStatusesForOrganizationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the Compute Optimizer enrollment (opt-in) status of organization member accounts, if your account is an organization management account. To get the enrollment status of standalone accounts, use the GetEnrollmentStatus action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_compute_optimizer.with_raw_response.get_enrollment_statuses_for_organization(
    XAmzTargetGetEnrollmentStatusesForOrganization.COMPUTE_OPTIMIZER_SERVICE_GET_ENROLLMENT_STATUSES_FOR_ORGANIZATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetEnrollmentStatusesForOrganizationErrorBody
```

**Async**

```python
result = await async_client.aws_compute_optimizer.with_raw_response.get_enrollment_statuses_for_organization(
    XAmzTargetGetEnrollmentStatusesForOrganization.COMPUTE_OPTIMIZER_SERVICE_GET_ENROLLMENT_STATUSES_FOR_ORGANIZATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetEnrollmentStatusesForOrganizationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetEnrollmentStatusesForOrganizationOrStr](amazon_compute_optimizer/models/enums/x_amz_target_get_enrollment_statuses_for_organization.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_compute_optimizer/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_compute_optimizer/core/results.py)&#91;None, [GetEnrollmentStatusesForOrganizationErrorBody](amazon_compute_optimizer/errors/get_enrollment_statuses_for_organization_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetEnrollmentStatusesForOrganizationErrorBody](amazon_compute_optimizer/errors/get_enrollment_statuses_for_organization_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 429, 500, 503 | <code>[RawError](amazon_compute_optimizer/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_compute_optimizer/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_lambda_function_recommendations(x_amz_target: XAmzTargetGetLambdaFunctionRecommendationsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetLambdaFunctionRecommendationsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns Lambda function recommendations. Compute Optimizer generates recommendations for functions that meet a specific set of requirements. For more information, see the Supported resources and requirements in the Compute Optimizer User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_compute_optimizer.with_raw_response.get_lambda_function_recommendations(
    XAmzTargetGetLambdaFunctionRecommendations.COMPUTE_OPTIMIZER_SERVICE_GET_LAMBDA_FUNCTION_RECOMMENDATIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetLambdaFunctionRecommendationsErrorBody
```

**Async**

```python
result = await async_client.aws_compute_optimizer.with_raw_response.get_lambda_function_recommendations(
    XAmzTargetGetLambdaFunctionRecommendations.COMPUTE_OPTIMIZER_SERVICE_GET_LAMBDA_FUNCTION_RECOMMENDATIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetLambdaFunctionRecommendationsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetLambdaFunctionRecommendationsOrStr](amazon_compute_optimizer/models/enums/x_amz_target_get_lambda_function_recommendations.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_compute_optimizer/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_compute_optimizer/core/results.py)&#91;None, [GetLambdaFunctionRecommendationsErrorBody](amazon_compute_optimizer/errors/get_lambda_function_recommendations_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetLambdaFunctionRecommendationsErrorBody](amazon_compute_optimizer/errors/get_lambda_function_recommendations_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 429, 500, 503 | <code>[RawError](amazon_compute_optimizer/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_compute_optimizer/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_recommendation_preferences(x_amz_target: XAmzTargetGetRecommendationPreferencesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetRecommendationPreferencesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns existing recommendation preferences, such as enhanced infrastructure metrics. Use the scope parameter to specify which preferences to return. You can specify to return preferences for an organization, a specific account ID, or a specific EC2 instance or Auto Scaling group Amazon Resource Name (ARN). For more information, see Activating enhanced infrastructure metrics in the Compute Optimizer User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_compute_optimizer.with_raw_response.get_recommendation_preferences(
    XAmzTargetGetRecommendationPreferences.COMPUTE_OPTIMIZER_SERVICE_GET_RECOMMENDATION_PREFERENCES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetRecommendationPreferencesErrorBody
```

**Async**

```python
result = await async_client.aws_compute_optimizer.with_raw_response.get_recommendation_preferences(
    XAmzTargetGetRecommendationPreferences.COMPUTE_OPTIMIZER_SERVICE_GET_RECOMMENDATION_PREFERENCES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetRecommendationPreferencesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetRecommendationPreferencesOrStr](amazon_compute_optimizer/models/enums/x_amz_target_get_recommendation_preferences.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_compute_optimizer/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_compute_optimizer/core/results.py)&#91;None, [GetRecommendationPreferencesErrorBody](amazon_compute_optimizer/errors/get_recommendation_preferences_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetRecommendationPreferencesErrorBody](amazon_compute_optimizer/errors/get_recommendation_preferences_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500, 503 | <code>[RawError](amazon_compute_optimizer/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_compute_optimizer/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_recommendation_summaries(x_amz_target: XAmzTargetGetRecommendationSummariesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetRecommendationSummariesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the optimization findings for an account. It returns the number of: Amazon EC2 instances in an account that are Underprovisioned, Overprovisioned, or Optimized. EC2Auto Scaling groups in an account that are NotOptimized, or Optimized. Amazon EBS volumes in an account that are NotOptimized, or Optimized. Lambda functions in an account that are NotOptimized, or Optimized. Amazon ECS services in an account that are Underprovisioned, Overprovisioned, or Optimized. Commercial software licenses in an account that are InsufficientMetrics, NotOptimized or Optimized. Amazon Aurora and Amazon RDS databases in an account that are Underprovisioned, Overprovisioned, Optimized, or NotOptimized.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_compute_optimizer.with_raw_response.get_recommendation_summaries(
    XAmzTargetGetRecommendationSummaries.COMPUTE_OPTIMIZER_SERVICE_GET_RECOMMENDATION_SUMMARIES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetRecommendationSummariesErrorBody
```

**Async**

```python
result = await async_client.aws_compute_optimizer.with_raw_response.get_recommendation_summaries(
    XAmzTargetGetRecommendationSummaries.COMPUTE_OPTIMIZER_SERVICE_GET_RECOMMENDATION_SUMMARIES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetRecommendationSummariesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetRecommendationSummariesOrStr](amazon_compute_optimizer/models/enums/x_amz_target_get_recommendation_summaries.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_compute_optimizer/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_compute_optimizer/core/results.py)&#91;None, [GetRecommendationSummariesErrorBody](amazon_compute_optimizer/errors/get_recommendation_summaries_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetRecommendationSummariesErrorBody](amazon_compute_optimizer/errors/get_recommendation_summaries_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 429, 500, 503 | <code>[RawError](amazon_compute_optimizer/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_compute_optimizer/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def put_recommendation_preferences(x_amz_target: XAmzTargetPutRecommendationPreferencesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, PutRecommendationPreferencesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a new recommendation preference or updates an existing recommendation preference, such as enhanced infrastructure metrics. For more information, see Activating enhanced infrastructure metrics in the Compute Optimizer User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_compute_optimizer.with_raw_response.put_recommendation_preferences(
    XAmzTargetPutRecommendationPreferences.COMPUTE_OPTIMIZER_SERVICE_PUT_RECOMMENDATION_PREFERENCES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutRecommendationPreferencesErrorBody
```

**Async**

```python
result = await async_client.aws_compute_optimizer.with_raw_response.put_recommendation_preferences(
    XAmzTargetPutRecommendationPreferences.COMPUTE_OPTIMIZER_SERVICE_PUT_RECOMMENDATION_PREFERENCES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutRecommendationPreferencesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetPutRecommendationPreferencesOrStr](amazon_compute_optimizer/models/enums/x_amz_target_put_recommendation_preferences.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_compute_optimizer/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_compute_optimizer/core/results.py)&#91;None, [PutRecommendationPreferencesErrorBody](amazon_compute_optimizer/errors/put_recommendation_preferences_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[PutRecommendationPreferencesErrorBody](amazon_compute_optimizer/errors/put_recommendation_preferences_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500, 503 | <code>[RawError](amazon_compute_optimizer/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_compute_optimizer/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_enrollment_status(x_amz_target: XAmzTargetUpdateEnrollmentStatusOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateEnrollmentStatusErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates the enrollment (opt in and opt out) status of an account to the Compute Optimizer service. If the account is a management account of an organization, this action can also be used to enroll member accounts of the organization. You must have the appropriate permissions to opt in to Compute Optimizer, to view its recommendations, and to opt out. For more information, see Controlling access with Amazon Web Services Identity and Access Management in the Compute Optimizer User Guide. When you opt in, Compute Optimizer automatically creates a service-linked role in your account to access its data. For more information, see Using Service-Linked Roles for Compute Optimizer in the Compute Optimizer User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_compute_optimizer.with_raw_response.update_enrollment_status(
    XAmzTargetUpdateEnrollmentStatus.COMPUTE_OPTIMIZER_SERVICE_UPDATE_ENROLLMENT_STATUS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateEnrollmentStatusErrorBody
```

**Async**

```python
result = await async_client.aws_compute_optimizer.with_raw_response.update_enrollment_status(
    XAmzTargetUpdateEnrollmentStatus.COMPUTE_OPTIMIZER_SERVICE_UPDATE_ENROLLMENT_STATUS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateEnrollmentStatusErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateEnrollmentStatusOrStr](amazon_compute_optimizer/models/enums/x_amz_target_update_enrollment_status.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_compute_optimizer/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_compute_optimizer/core/results.py)&#91;None, [UpdateEnrollmentStatusErrorBody](amazon_compute_optimizer/errors/update_enrollment_status_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateEnrollmentStatusErrorBody](amazon_compute_optimizer/errors/update_enrollment_status_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 429, 500, 503 | <code>[RawError](amazon_compute_optimizer/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_compute_optimizer/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Operations

> Source: [Operations](amazon_compute_optimizer/apis/operations.py)

<details>
<summary><code>def export_idle_recommendations(x_amz_target: XAmzTargetExportIdleRecommendationsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ExportIdleRecommendationsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Export optimization recommendations for your idle resources. Recommendations are exported in a comma-separated values (CSV) file, and its metadata in a JavaScript Object Notation (JSON) file, to an existing Amazon Simple Storage Service (Amazon S3) bucket that you specify. For more information, see Exporting Recommendations in the Compute Optimizer User Guide. You can have only one idle resource export job in progress per Amazon Web Services Region.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.export_idle_recommendations(
    XAmzTargetExportIdleRecommendations.COMPUTE_OPTIMIZER_SERVICE_EXPORT_IDLE_RECOMMENDATIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ExportIdleRecommendationsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.export_idle_recommendations(
    XAmzTargetExportIdleRecommendations.COMPUTE_OPTIMIZER_SERVICE_EXPORT_IDLE_RECOMMENDATIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ExportIdleRecommendationsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetExportIdleRecommendationsOrStr](amazon_compute_optimizer/models/enums/x_amz_target_export_idle_recommendations.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_compute_optimizer/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_compute_optimizer/core/results.py)&#91;None, [ExportIdleRecommendationsErrorBody](amazon_compute_optimizer/errors/export_idle_recommendations_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ExportIdleRecommendationsErrorBody](amazon_compute_optimizer/errors/export_idle_recommendations_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 429, 500, 503 | <code>[RawError](amazon_compute_optimizer/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_compute_optimizer/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def export_license_recommendations(x_amz_target: XAmzTargetExportLicenseRecommendationsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ExportLicenseRecommendationsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Export optimization recommendations for your licenses. Recommendations are exported in a comma-separated values (CSV) file, and its metadata in a JavaScript Object Notation (JSON) file, to an existing Amazon Simple Storage Service (Amazon S3) bucket that you specify. For more information, see Exporting Recommendations in the Compute Optimizer User Guide. You can have only one license export job in progress per Amazon Web Services Region.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.export_license_recommendations(
    XAmzTargetExportLicenseRecommendations.COMPUTE_OPTIMIZER_SERVICE_EXPORT_LICENSE_RECOMMENDATIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ExportLicenseRecommendationsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.export_license_recommendations(
    XAmzTargetExportLicenseRecommendations.COMPUTE_OPTIMIZER_SERVICE_EXPORT_LICENSE_RECOMMENDATIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ExportLicenseRecommendationsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetExportLicenseRecommendationsOrStr](amazon_compute_optimizer/models/enums/x_amz_target_export_license_recommendations.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_compute_optimizer/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_compute_optimizer/core/results.py)&#91;None, [ExportLicenseRecommendationsErrorBody](amazon_compute_optimizer/errors/export_license_recommendations_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ExportLicenseRecommendationsErrorBody](amazon_compute_optimizer/errors/export_license_recommendations_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 429, 500, 503 | <code>[RawError](amazon_compute_optimizer/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_compute_optimizer/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def export_rds_database_recommendations(x_amz_target: XAmzTargetExportRdsDatabaseRecommendationsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ExportRdsDatabaseRecommendationsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Export optimization recommendations for your Amazon Aurora and Amazon Relational Database Service (Amazon RDS) databases. Recommendations are exported in a comma-separated values (CSV) file, and its metadata in a JavaScript Object Notation (JSON) file, to an existing Amazon Simple Storage Service (Amazon S3) bucket that you specify. For more information, see Exporting Recommendations in the Compute Optimizer User Guide. You can have only one Amazon Aurora or RDS export job in progress per Amazon Web Services Region.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.export_rds_database_recommendations(
    XAmzTargetExportRdsDatabaseRecommendations.COMPUTE_OPTIMIZER_SERVICE_EXPORT_RDS_DATABASE_RECOMMENDATIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ExportRdsDatabaseRecommendationsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.export_rds_database_recommendations(
    XAmzTargetExportRdsDatabaseRecommendations.COMPUTE_OPTIMIZER_SERVICE_EXPORT_RDS_DATABASE_RECOMMENDATIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ExportRdsDatabaseRecommendationsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetExportRdsDatabaseRecommendationsOrStr](amazon_compute_optimizer/models/enums/x_amz_target_export_rds_database_recommendations.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_compute_optimizer/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_compute_optimizer/core/results.py)&#91;None, [ExportRdsDatabaseRecommendationsErrorBody](amazon_compute_optimizer/errors/export_rds_database_recommendations_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ExportRdsDatabaseRecommendationsErrorBody](amazon_compute_optimizer/errors/export_rds_database_recommendations_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 429, 500, 503 | <code>[RawError](amazon_compute_optimizer/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_compute_optimizer/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_enrollment_configuration(x_amz_target: XAmzTargetGetEnrollmentConfigurationOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetEnrollmentConfigurationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves the current enrollment configuration for Compute Optimizer Automation.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.get_enrollment_configuration(
    XAmzTargetGetEnrollmentConfiguration.COMPUTE_OPTIMIZER_AUTOMATION_SERVICE_GET_ENROLLMENT_CONFIGURATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetEnrollmentConfigurationErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_enrollment_configuration(
    XAmzTargetGetEnrollmentConfiguration.COMPUTE_OPTIMIZER_AUTOMATION_SERVICE_GET_ENROLLMENT_CONFIGURATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetEnrollmentConfigurationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetEnrollmentConfigurationOrStr](amazon_compute_optimizer/models/enums/x_amz_target_get_enrollment_configuration.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_compute_optimizer/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_compute_optimizer/core/results.py)&#91;None, [GetEnrollmentConfigurationErrorBody](amazon_compute_optimizer/errors/get_enrollment_configuration_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetEnrollmentConfigurationErrorBody](amazon_compute_optimizer/errors/get_enrollment_configuration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500, 503 | <code>[RawError](amazon_compute_optimizer/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_compute_optimizer/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_idle_recommendations(x_amz_target: XAmzTargetGetIdleRecommendationsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetIdleRecommendationsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns idle resource recommendations. Compute Optimizer generates recommendations for idle resources that meet a specific set of requirements. For more information, see Resource requirements in the Compute Optimizer User Guide

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.get_idle_recommendations(
    XAmzTargetGetIdleRecommendations.COMPUTE_OPTIMIZER_SERVICE_GET_IDLE_RECOMMENDATIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetIdleRecommendationsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_idle_recommendations(
    XAmzTargetGetIdleRecommendations.COMPUTE_OPTIMIZER_SERVICE_GET_IDLE_RECOMMENDATIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetIdleRecommendationsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetIdleRecommendationsOrStr](amazon_compute_optimizer/models/enums/x_amz_target_get_idle_recommendations.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_compute_optimizer/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_compute_optimizer/core/results.py)&#91;None, [GetIdleRecommendationsErrorBody](amazon_compute_optimizer/errors/get_idle_recommendations_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetIdleRecommendationsErrorBody](amazon_compute_optimizer/errors/get_idle_recommendations_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500, 503 | <code>[RawError](amazon_compute_optimizer/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_compute_optimizer/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_license_recommendations(x_amz_target: XAmzTargetGetLicenseRecommendationsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetLicenseRecommendationsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns license recommendations for Amazon EC2 instances that run on a specific license. Compute Optimizer generates recommendations for licenses that meet a specific set of requirements. For more information, see the Supported resources and requirements in the Compute Optimizer User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.get_license_recommendations(
    XAmzTargetGetLicenseRecommendations.COMPUTE_OPTIMIZER_SERVICE_GET_LICENSE_RECOMMENDATIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetLicenseRecommendationsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_license_recommendations(
    XAmzTargetGetLicenseRecommendations.COMPUTE_OPTIMIZER_SERVICE_GET_LICENSE_RECOMMENDATIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetLicenseRecommendationsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetLicenseRecommendationsOrStr](amazon_compute_optimizer/models/enums/x_amz_target_get_license_recommendations.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_compute_optimizer/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_compute_optimizer/core/results.py)&#91;None, [GetLicenseRecommendationsErrorBody](amazon_compute_optimizer/errors/get_license_recommendations_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetLicenseRecommendationsErrorBody](amazon_compute_optimizer/errors/get_license_recommendations_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500, 503 | <code>[RawError](amazon_compute_optimizer/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_compute_optimizer/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_rds_database_recommendation_projected_metrics(x_amz_target: XAmzTargetGetRdsDatabaseRecommendationProjectedMetricsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetRdsDatabaseRecommendationProjectedMetricsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the projected metrics of Aurora and RDS database recommendations.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.get_rds_database_recommendation_projected_metrics(
    XAmzTargetGetRdsDatabaseRecommendationProjectedMetrics.COMPUTE_OPTIMIZER_SERVICE_GET_RDS_DATABASE_RECOMMENDATION_PROJECTED_METRICS,
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetRdsDatabaseRecommendationProjectedMetricsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_rds_database_recommendation_projected_metrics(
    XAmzTargetGetRdsDatabaseRecommendationProjectedMetrics.COMPUTE_OPTIMIZER_SERVICE_GET_RDS_DATABASE_RECOMMENDATION_PROJECTED_METRICS,
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetRdsDatabaseRecommendationProjectedMetricsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetRdsDatabaseRecommendationProjectedMetricsOrStr](amazon_compute_optimizer/models/enums/x_amz_target_get_rds_database_recommendation_projected_metrics.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_compute_optimizer/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_compute_optimizer/core/results.py)&#91;None, [GetRdsDatabaseRecommendationProjectedMetricsErrorBody](amazon_compute_optimizer/errors/get_rds_database_recommendation_projected_metrics_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetRdsDatabaseRecommendationProjectedMetricsErrorBody](amazon_compute_optimizer/errors/get_rds_database_recommendation_projected_metrics_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500, 503 | <code>[RawError](amazon_compute_optimizer/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_compute_optimizer/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_rds_database_recommendations(x_amz_target: XAmzTargetGetRdsDatabaseRecommendationsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetRdsDatabaseRecommendationsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns Amazon Aurora and RDS database recommendations. Compute Optimizer generates recommendations for Amazon Aurora and RDS databases that meet a specific set of requirements. For more information, see the Supported resources and requirements in the Compute Optimizer User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.get_rds_database_recommendations(
    XAmzTargetGetRdsDatabaseRecommendations.COMPUTE_OPTIMIZER_SERVICE_GET_RDS_DATABASE_RECOMMENDATIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetRdsDatabaseRecommendationsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_rds_database_recommendations(
    XAmzTargetGetRdsDatabaseRecommendations.COMPUTE_OPTIMIZER_SERVICE_GET_RDS_DATABASE_RECOMMENDATIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetRdsDatabaseRecommendationsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetRdsDatabaseRecommendationsOrStr](amazon_compute_optimizer/models/enums/x_amz_target_get_rds_database_recommendations.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_compute_optimizer/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_compute_optimizer/core/results.py)&#91;None, [GetRdsDatabaseRecommendationsErrorBody](amazon_compute_optimizer/errors/get_rds_database_recommendations_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetRdsDatabaseRecommendationsErrorBody](amazon_compute_optimizer/errors/get_rds_database_recommendations_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500, 503 | <code>[RawError](amazon_compute_optimizer/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_compute_optimizer/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_automation_event_steps(x_amz_target: XAmzTargetListAutomationEventStepsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListAutomationEventStepsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the steps for a specific automation event. You can only list steps for events created within the past year.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_automation_event_steps(
    XAmzTargetListAutomationEventSteps.COMPUTE_OPTIMIZER_AUTOMATION_SERVICE_LIST_AUTOMATION_EVENT_STEPS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListAutomationEventStepsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_automation_event_steps(
    XAmzTargetListAutomationEventSteps.COMPUTE_OPTIMIZER_AUTOMATION_SERVICE_LIST_AUTOMATION_EVENT_STEPS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListAutomationEventStepsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListAutomationEventStepsOrStr](amazon_compute_optimizer/models/enums/x_amz_target_list_automation_event_steps.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_compute_optimizer/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_compute_optimizer/core/results.py)&#91;None, [ListAutomationEventStepsErrorBody](amazon_compute_optimizer/errors/list_automation_event_steps_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListAutomationEventStepsErrorBody](amazon_compute_optimizer/errors/list_automation_event_steps_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500, 503 | <code>[RawError](amazon_compute_optimizer/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_compute_optimizer/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_automation_event_summaries(x_amz_target: XAmzTargetListAutomationEventSummariesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListAutomationEventSummariesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Provides a summary of automation events based on specified filters. Only events created within the past year will be included in the summary.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_automation_event_summaries(
    XAmzTargetListAutomationEventSummaries.COMPUTE_OPTIMIZER_AUTOMATION_SERVICE_LIST_AUTOMATION_EVENT_SUMMARIES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListAutomationEventSummariesErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_automation_event_summaries(
    XAmzTargetListAutomationEventSummaries.COMPUTE_OPTIMIZER_AUTOMATION_SERVICE_LIST_AUTOMATION_EVENT_SUMMARIES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListAutomationEventSummariesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListAutomationEventSummariesOrStr](amazon_compute_optimizer/models/enums/x_amz_target_list_automation_event_summaries.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_compute_optimizer/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_compute_optimizer/core/results.py)&#91;None, [ListAutomationEventSummariesErrorBody](amazon_compute_optimizer/errors/list_automation_event_summaries_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListAutomationEventSummariesErrorBody](amazon_compute_optimizer/errors/list_automation_event_summaries_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 429, 500, 503 | <code>[RawError](amazon_compute_optimizer/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_compute_optimizer/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_automation_rule_preview(x_amz_target: XAmzTargetListAutomationRulePreviewOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListAutomationRulePreviewErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a preview of the recommended actions that match your Automation rule's configuration and criteria.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_automation_rule_preview(
    XAmzTargetListAutomationRulePreview.COMPUTE_OPTIMIZER_AUTOMATION_SERVICE_LIST_AUTOMATION_RULE_PREVIEW
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListAutomationRulePreviewErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_automation_rule_preview(
    XAmzTargetListAutomationRulePreview.COMPUTE_OPTIMIZER_AUTOMATION_SERVICE_LIST_AUTOMATION_RULE_PREVIEW
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListAutomationRulePreviewErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListAutomationRulePreviewOrStr](amazon_compute_optimizer/models/enums/x_amz_target_list_automation_rule_preview.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_compute_optimizer/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_compute_optimizer/core/results.py)&#91;None, [ListAutomationRulePreviewErrorBody](amazon_compute_optimizer/errors/list_automation_rule_preview_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListAutomationRulePreviewErrorBody](amazon_compute_optimizer/errors/list_automation_rule_preview_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 429, 500, 503 | <code>[RawError](amazon_compute_optimizer/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_compute_optimizer/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_automation_rule_preview_summaries(x_amz_target: XAmzTargetListAutomationRulePreviewSummariesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListAutomationRulePreviewSummariesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a summary of the recommended actions that match your rule preview configuration and criteria.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_automation_rule_preview_summaries(
    XAmzTargetListAutomationRulePreviewSummaries.COMPUTE_OPTIMIZER_AUTOMATION_SERVICE_LIST_AUTOMATION_RULE_PREVIEW_SUMMARIES,
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListAutomationRulePreviewSummariesErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_automation_rule_preview_summaries(
    XAmzTargetListAutomationRulePreviewSummaries.COMPUTE_OPTIMIZER_AUTOMATION_SERVICE_LIST_AUTOMATION_RULE_PREVIEW_SUMMARIES,
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListAutomationRulePreviewSummariesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListAutomationRulePreviewSummariesOrStr](amazon_compute_optimizer/models/enums/x_amz_target_list_automation_rule_preview_summaries.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_compute_optimizer/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_compute_optimizer/core/results.py)&#91;None, [ListAutomationRulePreviewSummariesErrorBody](amazon_compute_optimizer/errors/list_automation_rule_preview_summaries_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListAutomationRulePreviewSummariesErrorBody](amazon_compute_optimizer/errors/list_automation_rule_preview_summaries_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 429, 500, 503 | <code>[RawError](amazon_compute_optimizer/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_compute_optimizer/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_recommended_action_summaries(x_amz_target: XAmzTargetListRecommendedActionSummariesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListRecommendedActionSummariesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Provides a summary of recommended actions based on specified filters. Management accounts and delegated administrators can retrieve recommended actions that include associated member accounts. You can associate a member account using AssociateAccounts.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_recommended_action_summaries(
    XAmzTargetListRecommendedActionSummaries.COMPUTE_OPTIMIZER_AUTOMATION_SERVICE_LIST_RECOMMENDED_ACTION_SUMMARIES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListRecommendedActionSummariesErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_recommended_action_summaries(
    XAmzTargetListRecommendedActionSummaries.COMPUTE_OPTIMIZER_AUTOMATION_SERVICE_LIST_RECOMMENDED_ACTION_SUMMARIES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListRecommendedActionSummariesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListRecommendedActionSummariesOrStr](amazon_compute_optimizer/models/enums/x_amz_target_list_recommended_action_summaries.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_compute_optimizer/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_compute_optimizer/core/results.py)&#91;None, [ListRecommendedActionSummariesErrorBody](amazon_compute_optimizer/errors/list_recommended_action_summaries_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListRecommendedActionSummariesErrorBody](amazon_compute_optimizer/errors/list_recommended_action_summaries_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 429, 500, 503 | <code>[RawError](amazon_compute_optimizer/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_compute_optimizer/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_recommended_actions(x_amz_target: XAmzTargetListRecommendedActionsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListRecommendedActionsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the recommended actions based that match specified filters. Management accounts and delegated administrators can retrieve recommended actions that include associated member accounts. You can associate a member account using AssociateAccounts.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_recommended_actions(
    XAmzTargetListRecommendedActions.COMPUTE_OPTIMIZER_AUTOMATION_SERVICE_LIST_RECOMMENDED_ACTIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListRecommendedActionsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_recommended_actions(
    XAmzTargetListRecommendedActions.COMPUTE_OPTIMIZER_AUTOMATION_SERVICE_LIST_RECOMMENDED_ACTIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListRecommendedActionsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListRecommendedActionsOrStr](amazon_compute_optimizer/models/enums/x_amz_target_list_recommended_actions.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_compute_optimizer/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_compute_optimizer/core/results.py)&#91;None, [ListRecommendedActionsErrorBody](amazon_compute_optimizer/errors/list_recommended_actions_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListRecommendedActionsErrorBody](amazon_compute_optimizer/errors/list_recommended_actions_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 429, 500, 503 | <code>[RawError](amazon_compute_optimizer/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_compute_optimizer/core/results.py)</code> |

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

Lists the tags for a specified resource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_tags_for_resource(
    XAmzTargetListTagsForResource.COMPUTE_OPTIMIZER_AUTOMATION_SERVICE_LIST_TAGS_FOR_RESOURCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTagsForResourceErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_tags_for_resource(
    XAmzTargetListTagsForResource.COMPUTE_OPTIMIZER_AUTOMATION_SERVICE_LIST_TAGS_FOR_RESOURCE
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
| <code>x_amz_target</code> | <code>[XAmzTargetListTagsForResourceOrStr](amazon_compute_optimizer/models/enums/x_amz_target_list_tags_for_resource.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_compute_optimizer/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_compute_optimizer/core/results.py)&#91;None, [ListTagsForResourceErrorBody](amazon_compute_optimizer/errors/list_tags_for_resource_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListTagsForResourceErrorBody](amazon_compute_optimizer/errors/list_tags_for_resource_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500, 503 | <code>[RawError](amazon_compute_optimizer/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_compute_optimizer/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def rollback_automation_event(x_amz_target: XAmzTargetAwsComputeOptimizerOperationsApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, RollbackAutomationEventErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Initiates a rollback for a completed automation event. Management accounts and delegated administrators can only initiate a rollback for events belonging to associated member accounts. You can associate a member account using AssociateAccounts.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.rollback_automation_event(
    XAmzTargetAwsComputeOptimizerOperationsApi.COMPUTE_OPTIMIZER_AUTOMATION_SERVICE_ROLLBACK_AUTOMATION_EVENT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RollbackAutomationEventErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.rollback_automation_event(
    XAmzTargetAwsComputeOptimizerOperationsApi.COMPUTE_OPTIMIZER_AUTOMATION_SERVICE_ROLLBACK_AUTOMATION_EVENT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RollbackAutomationEventErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAwsComputeOptimizerOperationsApiOrStr](amazon_compute_optimizer/models/enums/x_amz_target_aws_compute_optimizer_operations_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_compute_optimizer/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_compute_optimizer/core/results.py)&#91;None, [RollbackAutomationEventErrorBody](amazon_compute_optimizer/errors/rollback_automation_event_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[RollbackAutomationEventErrorBody](amazon_compute_optimizer/errors/rollback_automation_event_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 409, 429, 500, 503 | <code>[RawError](amazon_compute_optimizer/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_compute_optimizer/core/results.py)</code> |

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

Adds tags to the specified resource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.tag_resource(
    XAmzTargetTagResource.COMPUTE_OPTIMIZER_AUTOMATION_SERVICE_TAG_RESOURCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type TagResourceErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.tag_resource(
    XAmzTargetTagResource.COMPUTE_OPTIMIZER_AUTOMATION_SERVICE_TAG_RESOURCE
)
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
| <code>x_amz_target</code> | <code>[XAmzTargetTagResourceOrStr](amazon_compute_optimizer/models/enums/x_amz_target_tag_resource.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_compute_optimizer/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_compute_optimizer/core/results.py)&#91;None, [TagResourceErrorBody](amazon_compute_optimizer/errors/tag_resource_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[TagResourceErrorBody](amazon_compute_optimizer/errors/tag_resource_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 409, 429, 500, 503 | <code>[RawError](amazon_compute_optimizer/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_compute_optimizer/core/results.py)</code> |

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

Removes tags from the specified resource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.untag_resource(
    XAmzTargetUntagResource.COMPUTE_OPTIMIZER_AUTOMATION_SERVICE_UNTAG_RESOURCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UntagResourceErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.untag_resource(
    XAmzTargetUntagResource.COMPUTE_OPTIMIZER_AUTOMATION_SERVICE_UNTAG_RESOURCE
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
| <code>x_amz_target</code> | <code>[XAmzTargetUntagResourceOrStr](amazon_compute_optimizer/models/enums/x_amz_target_untag_resource.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_compute_optimizer/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_compute_optimizer/core/results.py)&#91;None, [UntagResourceErrorBody](amazon_compute_optimizer/errors/untag_resource_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UntagResourceErrorBody](amazon_compute_optimizer/errors/untag_resource_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 409, 429, 500, 503 | <code>[RawError](amazon_compute_optimizer/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_compute_optimizer/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_enrollment_configuration(x_amz_target: XAmzTargetUpdateEnrollmentConfigurationOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateEnrollmentConfigurationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates your account’s Compute Optimizer Automation enrollment configuration.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.update_enrollment_configuration(
    XAmzTargetUpdateEnrollmentConfiguration.COMPUTE_OPTIMIZER_AUTOMATION_SERVICE_UPDATE_ENROLLMENT_CONFIGURATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateEnrollmentConfigurationErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.update_enrollment_configuration(
    XAmzTargetUpdateEnrollmentConfiguration.COMPUTE_OPTIMIZER_AUTOMATION_SERVICE_UPDATE_ENROLLMENT_CONFIGURATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateEnrollmentConfigurationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateEnrollmentConfigurationOrStr](amazon_compute_optimizer/models/enums/x_amz_target_update_enrollment_configuration.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_compute_optimizer/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_compute_optimizer/core/results.py)&#91;None, [UpdateEnrollmentConfigurationErrorBody](amazon_compute_optimizer/errors/update_enrollment_configuration_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateEnrollmentConfigurationErrorBody](amazon_compute_optimizer/errors/update_enrollment_configuration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 409, 429, 500, 503 | <code>[RawError](amazon_compute_optimizer/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_compute_optimizer/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

