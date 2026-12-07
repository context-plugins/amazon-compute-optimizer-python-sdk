<!-- Generated file — do not edit; regenerated with the SDK. -->

# Operations — operations

Accessor: `client.operations` · Source: `amazon_compute_optimizer/apis/operations.py` · 19 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.operations.export_idle_recommendations

- **Route**: `POST /#ExportIdleRecommendations`
- **Auth**: `sigv4`
- **Server**: `default_aws_compute_optimizer_aws_compute_optimizer_api`
- **Signature**: `def export_idle_recommendations(x_amz_target: XAmzTargetExportIdleRecommendationsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ExportIdleRecommendationsErrorBody]`
- **Error**: `ExportIdleRecommendationsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 429, 500, 503, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetExportIdleRecommendationsOrStr` | `amazon_compute_optimizer/models/enums/x_amz_target_export_idle_recommendations.py` |
| `ExportIdleRecommendationsErrorBody` | `amazon_compute_optimizer/errors/export_idle_recommendations_error.py` |

### client.operations.export_license_recommendations

- **Route**: `POST /#ExportLicenseRecommendations`
- **Auth**: `sigv4`
- **Server**: `default_aws_compute_optimizer_aws_compute_optimizer_api`
- **Signature**: `def export_license_recommendations(x_amz_target: XAmzTargetExportLicenseRecommendationsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ExportLicenseRecommendationsErrorBody]`
- **Error**: `ExportLicenseRecommendationsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 429, 500, 503, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetExportLicenseRecommendationsOrStr` | `amazon_compute_optimizer/models/enums/x_amz_target_export_license_recommendations.py` |
| `ExportLicenseRecommendationsErrorBody` | `amazon_compute_optimizer/errors/export_license_recommendations_error.py` |

### client.operations.export_rds_database_recommendations

- **Route**: `POST /#ExportRDSDatabaseRecommendations`
- **Auth**: `sigv4`
- **Server**: `default_aws_compute_optimizer_aws_compute_optimizer_api`
- **Signature**: `def export_rds_database_recommendations(x_amz_target: XAmzTargetExportRdsDatabaseRecommendationsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ExportRdsDatabaseRecommendationsErrorBody]`
- **Error**: `ExportRdsDatabaseRecommendationsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 429, 500, 503, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetExportRdsDatabaseRecommendationsOrStr` | `amazon_compute_optimizer/models/enums/x_amz_target_export_rds_database_recommendations.py` |
| `ExportRdsDatabaseRecommendationsErrorBody` | `amazon_compute_optimizer/errors/export_rds_database_recommendations_error.py` |

### client.operations.get_enrollment_configuration

- **Route**: `POST /#GetEnrollmentConfiguration`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_enrollment_configuration(x_amz_target: XAmzTargetGetEnrollmentConfigurationOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetEnrollmentConfigurationErrorBody]`
- **Error**: `GetEnrollmentConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, 503, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetEnrollmentConfigurationOrStr` | `amazon_compute_optimizer/models/enums/x_amz_target_get_enrollment_configuration.py` |
| `GetEnrollmentConfigurationErrorBody` | `amazon_compute_optimizer/errors/get_enrollment_configuration_error.py` |

### client.operations.get_idle_recommendations

- **Route**: `POST /#GetIdleRecommendations`
- **Auth**: `sigv4`
- **Server**: `default_aws_compute_optimizer_aws_compute_optimizer_api`
- **Signature**: `def get_idle_recommendations(x_amz_target: XAmzTargetGetIdleRecommendationsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetIdleRecommendationsErrorBody]`
- **Error**: `GetIdleRecommendationsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, 503, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetIdleRecommendationsOrStr` | `amazon_compute_optimizer/models/enums/x_amz_target_get_idle_recommendations.py` |
| `GetIdleRecommendationsErrorBody` | `amazon_compute_optimizer/errors/get_idle_recommendations_error.py` |

### client.operations.get_license_recommendations

- **Route**: `POST /#GetLicenseRecommendations`
- **Auth**: `sigv4`
- **Server**: `default_aws_compute_optimizer_aws_compute_optimizer_api`
- **Signature**: `def get_license_recommendations(x_amz_target: XAmzTargetGetLicenseRecommendationsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetLicenseRecommendationsErrorBody]`
- **Error**: `GetLicenseRecommendationsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, 503, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetLicenseRecommendationsOrStr` | `amazon_compute_optimizer/models/enums/x_amz_target_get_license_recommendations.py` |
| `GetLicenseRecommendationsErrorBody` | `amazon_compute_optimizer/errors/get_license_recommendations_error.py` |

### client.operations.get_rds_database_recommendation_projected_metrics

- **Route**: `POST /#GetRDSDatabaseRecommendationProjectedMetrics`
- **Auth**: `sigv4`
- **Server**: `default_aws_compute_optimizer_aws_compute_optimizer_api`
- **Signature**: `def get_rds_database_recommendation_projected_metrics(x_amz_target: XAmzTargetGetRdsDatabaseRecommendationProjectedMetricsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetRdsDatabaseRecommendationProjectedMetricsErrorBody]`
- **Error**: `GetRdsDatabaseRecommendationProjectedMetricsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, 503, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetRdsDatabaseRecommendationProjectedMetricsOrStr` | `amazon_compute_optimizer/models/enums/x_amz_target_get_rds_database_recommendation_projected_metrics.py` |
| `GetRdsDatabaseRecommendationProjectedMetricsErrorBody` | `amazon_compute_optimizer/errors/get_rds_database_recommendation_projected_metrics_error.py` |

### client.operations.get_rds_database_recommendations

- **Route**: `POST /#GetRDSDatabaseRecommendations`
- **Auth**: `sigv4`
- **Server**: `default_aws_compute_optimizer_aws_compute_optimizer_api`
- **Signature**: `def get_rds_database_recommendations(x_amz_target: XAmzTargetGetRdsDatabaseRecommendationsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetRdsDatabaseRecommendationsErrorBody]`
- **Error**: `GetRdsDatabaseRecommendationsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, 503, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetRdsDatabaseRecommendationsOrStr` | `amazon_compute_optimizer/models/enums/x_amz_target_get_rds_database_recommendations.py` |
| `GetRdsDatabaseRecommendationsErrorBody` | `amazon_compute_optimizer/errors/get_rds_database_recommendations_error.py` |

### client.operations.list_automation_event_steps

- **Route**: `POST /#ListAutomationEventSteps`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_automation_event_steps(x_amz_target: XAmzTargetListAutomationEventStepsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListAutomationEventStepsErrorBody]`
- **Error**: `ListAutomationEventStepsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, 503, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListAutomationEventStepsOrStr` | `amazon_compute_optimizer/models/enums/x_amz_target_list_automation_event_steps.py` |
| `ListAutomationEventStepsErrorBody` | `amazon_compute_optimizer/errors/list_automation_event_steps_error.py` |

### client.operations.list_automation_event_summaries

- **Route**: `POST /#ListAutomationEventSummaries`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_automation_event_summaries(x_amz_target: XAmzTargetListAutomationEventSummariesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListAutomationEventSummariesErrorBody]`
- **Error**: `ListAutomationEventSummariesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 429, 500, 503, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListAutomationEventSummariesOrStr` | `amazon_compute_optimizer/models/enums/x_amz_target_list_automation_event_summaries.py` |
| `ListAutomationEventSummariesErrorBody` | `amazon_compute_optimizer/errors/list_automation_event_summaries_error.py` |

### client.operations.list_automation_rule_preview

- **Route**: `POST /#ListAutomationRulePreview`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_automation_rule_preview(x_amz_target: XAmzTargetListAutomationRulePreviewOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListAutomationRulePreviewErrorBody]`
- **Error**: `ListAutomationRulePreviewErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 429, 500, 503, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListAutomationRulePreviewOrStr` | `amazon_compute_optimizer/models/enums/x_amz_target_list_automation_rule_preview.py` |
| `ListAutomationRulePreviewErrorBody` | `amazon_compute_optimizer/errors/list_automation_rule_preview_error.py` |

### client.operations.list_automation_rule_preview_summaries

- **Route**: `POST /#ListAutomationRulePreviewSummaries`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_automation_rule_preview_summaries(x_amz_target: XAmzTargetListAutomationRulePreviewSummariesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListAutomationRulePreviewSummariesErrorBody]`
- **Error**: `ListAutomationRulePreviewSummariesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 429, 500, 503, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListAutomationRulePreviewSummariesOrStr` | `amazon_compute_optimizer/models/enums/x_amz_target_list_automation_rule_preview_summaries.py` |
| `ListAutomationRulePreviewSummariesErrorBody` | `amazon_compute_optimizer/errors/list_automation_rule_preview_summaries_error.py` |

### client.operations.list_recommended_action_summaries

- **Route**: `POST /#ListRecommendedActionSummaries`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_recommended_action_summaries(x_amz_target: XAmzTargetListRecommendedActionSummariesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListRecommendedActionSummariesErrorBody]`
- **Error**: `ListRecommendedActionSummariesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 429, 500, 503, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListRecommendedActionSummariesOrStr` | `amazon_compute_optimizer/models/enums/x_amz_target_list_recommended_action_summaries.py` |
| `ListRecommendedActionSummariesErrorBody` | `amazon_compute_optimizer/errors/list_recommended_action_summaries_error.py` |

### client.operations.list_recommended_actions

- **Route**: `POST /#ListRecommendedActions`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_recommended_actions(x_amz_target: XAmzTargetListRecommendedActionsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListRecommendedActionsErrorBody]`
- **Error**: `ListRecommendedActionsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 429, 500, 503, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListRecommendedActionsOrStr` | `amazon_compute_optimizer/models/enums/x_amz_target_list_recommended_actions.py` |
| `ListRecommendedActionsErrorBody` | `amazon_compute_optimizer/errors/list_recommended_actions_error.py` |

### client.operations.list_tags_for_resource

- **Route**: `POST /#ListTagsForResource`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_tags_for_resource(x_amz_target: XAmzTargetListTagsForResourceOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListTagsForResourceErrorBody]`
- **Error**: `ListTagsForResourceErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, 503, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListTagsForResourceOrStr` | `amazon_compute_optimizer/models/enums/x_amz_target_list_tags_for_resource.py` |
| `ListTagsForResourceErrorBody` | `amazon_compute_optimizer/errors/list_tags_for_resource_error.py` |

### client.operations.rollback_automation_event

- **Route**: `POST /#RollbackAutomationEvent`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def rollback_automation_event(x_amz_target: XAmzTargetAwsComputeOptimizerOperationsApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RollbackAutomationEventErrorBody]`
- **Error**: `RollbackAutomationEventErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 409, 429, 500, 503, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAwsComputeOptimizerOperationsApiOrStr` | `amazon_compute_optimizer/models/enums/x_amz_target_aws_compute_optimizer_operations_api.py` |
| `RollbackAutomationEventErrorBody` | `amazon_compute_optimizer/errors/rollback_automation_event_error.py` |

### client.operations.tag_resource

- **Route**: `POST /#TagResource`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def tag_resource(x_amz_target: XAmzTargetTagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, TagResourceErrorBody]`
- **Error**: `TagResourceErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 409, 429, 500, 503, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetTagResourceOrStr` | `amazon_compute_optimizer/models/enums/x_amz_target_tag_resource.py` |
| `TagResourceErrorBody` | `amazon_compute_optimizer/errors/tag_resource_error.py` |

### client.operations.untag_resource

- **Route**: `POST /#UntagResource`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def untag_resource(x_amz_target: XAmzTargetUntagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UntagResourceErrorBody]`
- **Error**: `UntagResourceErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 409, 429, 500, 503, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUntagResourceOrStr` | `amazon_compute_optimizer/models/enums/x_amz_target_untag_resource.py` |
| `UntagResourceErrorBody` | `amazon_compute_optimizer/errors/untag_resource_error.py` |

### client.operations.update_enrollment_configuration

- **Route**: `POST /#UpdateEnrollmentConfiguration`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_enrollment_configuration(x_amz_target: XAmzTargetUpdateEnrollmentConfigurationOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateEnrollmentConfigurationErrorBody]`
- **Error**: `UpdateEnrollmentConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 409, 429, 500, 503, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateEnrollmentConfigurationOrStr` | `amazon_compute_optimizer/models/enums/x_amz_target_update_enrollment_configuration.py` |
| `UpdateEnrollmentConfigurationErrorBody` | `amazon_compute_optimizer/errors/update_enrollment_configuration_error.py` |

