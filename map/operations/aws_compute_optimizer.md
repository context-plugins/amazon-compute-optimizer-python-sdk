<!-- Generated file — do not edit; regenerated with the SDK. -->

# AwsComputeOptimizer — operations

Accessor: `client.aws_compute_optimizer` · Source: `amazon_compute_optimizer/apis/aws_compute_optimizer.py` · 21 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.aws_compute_optimizer.delete_recommendation_preferences

- **Route**: `POST /#DeleteRecommendationPreferences`
- **Auth**: `sigv4`
- **Server**: `default_aws_compute_optimizer_aws_compute_optimizer_api`
- **Signature**: `def delete_recommendation_preferences(x_amz_target: XAmzTargetAwsComputeOptimizerAwsComputeOptimizerApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteRecommendationPreferencesErrorBody]`
- **Error**: `DeleteRecommendationPreferencesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, 503, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAwsComputeOptimizerAwsComputeOptimizerApiOrStr` | `amazon_compute_optimizer/models/enums/x_amz_target_aws_compute_optimizer_aws_compute_optimizer_api.py` |
| `DeleteRecommendationPreferencesErrorBody` | `amazon_compute_optimizer/errors/delete_recommendation_preferences_error.py` |

### client.aws_compute_optimizer.describe_recommendation_export_jobs

- **Route**: `POST /#DescribeRecommendationExportJobs`
- **Auth**: `sigv4`
- **Server**: `default_aws_compute_optimizer_aws_compute_optimizer_api`
- **Signature**: `def describe_recommendation_export_jobs(x_amz_target: XAmzTargetDescribeRecommendationExportJobsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeRecommendationExportJobsErrorBody]`
- **Error**: `DescribeRecommendationExportJobsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, 503, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeRecommendationExportJobsOrStr` | `amazon_compute_optimizer/models/enums/x_amz_target_describe_recommendation_export_jobs.py` |
| `DescribeRecommendationExportJobsErrorBody` | `amazon_compute_optimizer/errors/describe_recommendation_export_jobs_error.py` |

### client.aws_compute_optimizer.export_auto_scaling_group_recommendations

- **Route**: `POST /#ExportAutoScalingGroupRecommendations`
- **Auth**: `sigv4`
- **Server**: `default_aws_compute_optimizer_aws_compute_optimizer_api`
- **Signature**: `def export_auto_scaling_group_recommendations(x_amz_target: XAmzTargetExportAutoScalingGroupRecommendationsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ExportAutoScalingGroupRecommendationsErrorBody]`
- **Error**: `ExportAutoScalingGroupRecommendationsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 429, 500, 503, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetExportAutoScalingGroupRecommendationsOrStr` | `amazon_compute_optimizer/models/enums/x_amz_target_export_auto_scaling_group_recommendations.py` |
| `ExportAutoScalingGroupRecommendationsErrorBody` | `amazon_compute_optimizer/errors/export_auto_scaling_group_recommendations_error.py` |

### client.aws_compute_optimizer.export_ebs_volume_recommendations

- **Route**: `POST /#ExportEBSVolumeRecommendations`
- **Auth**: `sigv4`
- **Server**: `default_aws_compute_optimizer_aws_compute_optimizer_api`
- **Signature**: `def export_ebs_volume_recommendations(x_amz_target: XAmzTargetExportEbsVolumeRecommendationsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ExportEbsVolumeRecommendationsErrorBody]`
- **Error**: `ExportEbsVolumeRecommendationsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 429, 500, 503, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetExportEbsVolumeRecommendationsOrStr` | `amazon_compute_optimizer/models/enums/x_amz_target_export_ebs_volume_recommendations.py` |
| `ExportEbsVolumeRecommendationsErrorBody` | `amazon_compute_optimizer/errors/export_ebs_volume_recommendations_error.py` |

### client.aws_compute_optimizer.export_ec2_instance_recommendations

- **Route**: `POST /#ExportEC2InstanceRecommendations`
- **Auth**: `sigv4`
- **Server**: `default_aws_compute_optimizer_aws_compute_optimizer_api`
- **Signature**: `def export_ec2_instance_recommendations(x_amz_target: XAmzTargetExportEc2InstanceRecommendationsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ExportEc2InstanceRecommendationsErrorBody]`
- **Error**: `ExportEc2InstanceRecommendationsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 429, 500, 503, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetExportEc2InstanceRecommendationsOrStr` | `amazon_compute_optimizer/models/enums/x_amz_target_export_ec2_instance_recommendations.py` |
| `ExportEc2InstanceRecommendationsErrorBody` | `amazon_compute_optimizer/errors/export_ec2_instance_recommendations_error.py` |

### client.aws_compute_optimizer.export_ecs_service_recommendations

- **Route**: `POST /#ExportECSServiceRecommendations`
- **Auth**: `sigv4`
- **Server**: `default_aws_compute_optimizer_aws_compute_optimizer_api`
- **Signature**: `def export_ecs_service_recommendations(x_amz_target: XAmzTargetExportEcsServiceRecommendationsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ExportEcsServiceRecommendationsErrorBody]`
- **Error**: `ExportEcsServiceRecommendationsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 429, 500, 503, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetExportEcsServiceRecommendationsOrStr` | `amazon_compute_optimizer/models/enums/x_amz_target_export_ecs_service_recommendations.py` |
| `ExportEcsServiceRecommendationsErrorBody` | `amazon_compute_optimizer/errors/export_ecs_service_recommendations_error.py` |

### client.aws_compute_optimizer.export_lambda_function_recommendations

- **Route**: `POST /#ExportLambdaFunctionRecommendations`
- **Auth**: `sigv4`
- **Server**: `default_aws_compute_optimizer_aws_compute_optimizer_api`
- **Signature**: `def export_lambda_function_recommendations(x_amz_target: XAmzTargetExportLambdaFunctionRecommendationsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ExportLambdaFunctionRecommendationsErrorBody]`
- **Error**: `ExportLambdaFunctionRecommendationsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 429, 500, 503, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetExportLambdaFunctionRecommendationsOrStr` | `amazon_compute_optimizer/models/enums/x_amz_target_export_lambda_function_recommendations.py` |
| `ExportLambdaFunctionRecommendationsErrorBody` | `amazon_compute_optimizer/errors/export_lambda_function_recommendations_error.py` |

### client.aws_compute_optimizer.get_auto_scaling_group_recommendations

- **Route**: `POST /#GetAutoScalingGroupRecommendations`
- **Auth**: `sigv4`
- **Server**: `default_aws_compute_optimizer_aws_compute_optimizer_api`
- **Signature**: `def get_auto_scaling_group_recommendations(x_amz_target: XAmzTargetGetAutoScalingGroupRecommendationsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetAutoScalingGroupRecommendationsErrorBody]`
- **Error**: `GetAutoScalingGroupRecommendationsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, 503, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetAutoScalingGroupRecommendationsOrStr` | `amazon_compute_optimizer/models/enums/x_amz_target_get_auto_scaling_group_recommendations.py` |
| `GetAutoScalingGroupRecommendationsErrorBody` | `amazon_compute_optimizer/errors/get_auto_scaling_group_recommendations_error.py` |

### client.aws_compute_optimizer.get_ebs_volume_recommendations

- **Route**: `POST /#GetEBSVolumeRecommendations`
- **Auth**: `sigv4`
- **Server**: `default_aws_compute_optimizer_aws_compute_optimizer_api`
- **Signature**: `def get_ebs_volume_recommendations(x_amz_target: XAmzTargetGetEbsVolumeRecommendationsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetEbsVolumeRecommendationsErrorBody]`
- **Error**: `GetEbsVolumeRecommendationsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, 503, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetEbsVolumeRecommendationsOrStr` | `amazon_compute_optimizer/models/enums/x_amz_target_get_ebs_volume_recommendations.py` |
| `GetEbsVolumeRecommendationsErrorBody` | `amazon_compute_optimizer/errors/get_ebs_volume_recommendations_error.py` |

### client.aws_compute_optimizer.get_ec2_instance_recommendations

- **Route**: `POST /#GetEC2InstanceRecommendations`
- **Auth**: `sigv4`
- **Server**: `default_aws_compute_optimizer_aws_compute_optimizer_api`
- **Signature**: `def get_ec2_instance_recommendations(x_amz_target: XAmzTargetGetEc2InstanceRecommendationsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetEc2InstanceRecommendationsErrorBody]`
- **Error**: `GetEc2InstanceRecommendationsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, 503, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetEc2InstanceRecommendationsOrStr` | `amazon_compute_optimizer/models/enums/x_amz_target_get_ec2_instance_recommendations.py` |
| `GetEc2InstanceRecommendationsErrorBody` | `amazon_compute_optimizer/errors/get_ec2_instance_recommendations_error.py` |

### client.aws_compute_optimizer.get_ec2_recommendation_projected_metrics

- **Route**: `POST /#GetEC2RecommendationProjectedMetrics`
- **Auth**: `sigv4`
- **Server**: `default_aws_compute_optimizer_aws_compute_optimizer_api`
- **Signature**: `def get_ec2_recommendation_projected_metrics(x_amz_target: XAmzTargetGetEc2RecommendationProjectedMetricsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetEc2RecommendationProjectedMetricsErrorBody]`
- **Error**: `GetEc2RecommendationProjectedMetricsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, 503, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetEc2RecommendationProjectedMetricsOrStr` | `amazon_compute_optimizer/models/enums/x_amz_target_get_ec2_recommendation_projected_metrics.py` |
| `GetEc2RecommendationProjectedMetricsErrorBody` | `amazon_compute_optimizer/errors/get_ec2_recommendation_projected_metrics_error.py` |

### client.aws_compute_optimizer.get_ecs_service_recommendation_projected_metrics

- **Route**: `POST /#GetECSServiceRecommendationProjectedMetrics`
- **Auth**: `sigv4`
- **Server**: `default_aws_compute_optimizer_aws_compute_optimizer_api`
- **Signature**: `def get_ecs_service_recommendation_projected_metrics(x_amz_target: XAmzTargetGetEcsServiceRecommendationProjectedMetricsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetEcsServiceRecommendationProjectedMetricsErrorBody]`
- **Error**: `GetEcsServiceRecommendationProjectedMetricsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, 503, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetEcsServiceRecommendationProjectedMetricsOrStr` | `amazon_compute_optimizer/models/enums/x_amz_target_get_ecs_service_recommendation_projected_metrics.py` |
| `GetEcsServiceRecommendationProjectedMetricsErrorBody` | `amazon_compute_optimizer/errors/get_ecs_service_recommendation_projected_metrics_error.py` |

### client.aws_compute_optimizer.get_ecs_service_recommendations

- **Route**: `POST /#GetECSServiceRecommendations`
- **Auth**: `sigv4`
- **Server**: `default_aws_compute_optimizer_aws_compute_optimizer_api`
- **Signature**: `def get_ecs_service_recommendations(x_amz_target: XAmzTargetGetEcsServiceRecommendationsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetEcsServiceRecommendationsErrorBody]`
- **Error**: `GetEcsServiceRecommendationsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, 503, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetEcsServiceRecommendationsOrStr` | `amazon_compute_optimizer/models/enums/x_amz_target_get_ecs_service_recommendations.py` |
| `GetEcsServiceRecommendationsErrorBody` | `amazon_compute_optimizer/errors/get_ecs_service_recommendations_error.py` |

### client.aws_compute_optimizer.get_effective_recommendation_preferences

- **Route**: `POST /#GetEffectiveRecommendationPreferences`
- **Auth**: `sigv4`
- **Server**: `default_aws_compute_optimizer_aws_compute_optimizer_api`
- **Signature**: `def get_effective_recommendation_preferences(x_amz_target: XAmzTargetGetEffectiveRecommendationPreferencesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetEffectiveRecommendationPreferencesErrorBody]`
- **Error**: `GetEffectiveRecommendationPreferencesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, 503, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetEffectiveRecommendationPreferencesOrStr` | `amazon_compute_optimizer/models/enums/x_amz_target_get_effective_recommendation_preferences.py` |
| `GetEffectiveRecommendationPreferencesErrorBody` | `amazon_compute_optimizer/errors/get_effective_recommendation_preferences_error.py` |

### client.aws_compute_optimizer.get_enrollment_status

- **Route**: `POST /#GetEnrollmentStatus`
- **Auth**: `sigv4`
- **Server**: `default_aws_compute_optimizer_aws_compute_optimizer_api`
- **Signature**: `def get_enrollment_status(x_amz_target: XAmzTargetGetEnrollmentStatusOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetEnrollmentStatusErrorBody]`
- **Error**: `GetEnrollmentStatusErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 429, 500, 503, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetEnrollmentStatusOrStr` | `amazon_compute_optimizer/models/enums/x_amz_target_get_enrollment_status.py` |
| `GetEnrollmentStatusErrorBody` | `amazon_compute_optimizer/errors/get_enrollment_status_error.py` |

### client.aws_compute_optimizer.get_enrollment_statuses_for_organization

- **Route**: `POST /#GetEnrollmentStatusesForOrganization`
- **Auth**: `sigv4`
- **Server**: `default_aws_compute_optimizer_aws_compute_optimizer_api`
- **Signature**: `def get_enrollment_statuses_for_organization(x_amz_target: XAmzTargetGetEnrollmentStatusesForOrganizationOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetEnrollmentStatusesForOrganizationErrorBody]`
- **Error**: `GetEnrollmentStatusesForOrganizationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 429, 500, 503, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetEnrollmentStatusesForOrganizationOrStr` | `amazon_compute_optimizer/models/enums/x_amz_target_get_enrollment_statuses_for_organization.py` |
| `GetEnrollmentStatusesForOrganizationErrorBody` | `amazon_compute_optimizer/errors/get_enrollment_statuses_for_organization_error.py` |

### client.aws_compute_optimizer.get_lambda_function_recommendations

- **Route**: `POST /#GetLambdaFunctionRecommendations`
- **Auth**: `sigv4`
- **Server**: `default_aws_compute_optimizer_aws_compute_optimizer_api`
- **Signature**: `def get_lambda_function_recommendations(x_amz_target: XAmzTargetGetLambdaFunctionRecommendationsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetLambdaFunctionRecommendationsErrorBody]`
- **Error**: `GetLambdaFunctionRecommendationsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 429, 500, 503, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetLambdaFunctionRecommendationsOrStr` | `amazon_compute_optimizer/models/enums/x_amz_target_get_lambda_function_recommendations.py` |
| `GetLambdaFunctionRecommendationsErrorBody` | `amazon_compute_optimizer/errors/get_lambda_function_recommendations_error.py` |

### client.aws_compute_optimizer.get_recommendation_preferences

- **Route**: `POST /#GetRecommendationPreferences`
- **Auth**: `sigv4`
- **Server**: `default_aws_compute_optimizer_aws_compute_optimizer_api`
- **Signature**: `def get_recommendation_preferences(x_amz_target: XAmzTargetGetRecommendationPreferencesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetRecommendationPreferencesErrorBody]`
- **Error**: `GetRecommendationPreferencesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, 503, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetRecommendationPreferencesOrStr` | `amazon_compute_optimizer/models/enums/x_amz_target_get_recommendation_preferences.py` |
| `GetRecommendationPreferencesErrorBody` | `amazon_compute_optimizer/errors/get_recommendation_preferences_error.py` |

### client.aws_compute_optimizer.get_recommendation_summaries

- **Route**: `POST /#GetRecommendationSummaries`
- **Auth**: `sigv4`
- **Server**: `default_aws_compute_optimizer_aws_compute_optimizer_api`
- **Signature**: `def get_recommendation_summaries(x_amz_target: XAmzTargetGetRecommendationSummariesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetRecommendationSummariesErrorBody]`
- **Error**: `GetRecommendationSummariesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 429, 500, 503, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetRecommendationSummariesOrStr` | `amazon_compute_optimizer/models/enums/x_amz_target_get_recommendation_summaries.py` |
| `GetRecommendationSummariesErrorBody` | `amazon_compute_optimizer/errors/get_recommendation_summaries_error.py` |

### client.aws_compute_optimizer.put_recommendation_preferences

- **Route**: `POST /#PutRecommendationPreferences`
- **Auth**: `sigv4`
- **Server**: `default_aws_compute_optimizer_aws_compute_optimizer_api`
- **Signature**: `def put_recommendation_preferences(x_amz_target: XAmzTargetPutRecommendationPreferencesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, PutRecommendationPreferencesErrorBody]`
- **Error**: `PutRecommendationPreferencesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, 503, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetPutRecommendationPreferencesOrStr` | `amazon_compute_optimizer/models/enums/x_amz_target_put_recommendation_preferences.py` |
| `PutRecommendationPreferencesErrorBody` | `amazon_compute_optimizer/errors/put_recommendation_preferences_error.py` |

### client.aws_compute_optimizer.update_enrollment_status

- **Route**: `POST /#UpdateEnrollmentStatus`
- **Auth**: `sigv4`
- **Server**: `default_aws_compute_optimizer_aws_compute_optimizer_api`
- **Signature**: `def update_enrollment_status(x_amz_target: XAmzTargetUpdateEnrollmentStatusOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateEnrollmentStatusErrorBody]`
- **Error**: `UpdateEnrollmentStatusErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 429, 500, 503, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateEnrollmentStatusOrStr` | `amazon_compute_optimizer/models/enums/x_amz_target_update_enrollment_status.py` |
| `UpdateEnrollmentStatusErrorBody` | `amazon_compute_optimizer/errors/update_enrollment_status_error.py` |

