from . import enums
from .access_denied_exception import AccessDeniedException, AccessDeniedExceptionDict
from .access_denied_exception_error import AccessDeniedExceptionError, AccessDeniedExceptionErrorDict
from .account_enrollment_status import AccountEnrollmentStatus, AccountEnrollmentStatusDict
from .account_info import AccountInfo, AccountInfoDict
from .aco_automation_estimated_monthly_savings import (
    AcoAutomationEstimatedMonthlySavings,
    AcoAutomationEstimatedMonthlySavingsDict,
)
from .aco_automation_filter import AcoAutomationFilter, AcoAutomationFilterDict
from .aco_automation_tag import AcoAutomationTag, AcoAutomationTagDict
from .aco_automation_throttling_exception import AcoAutomationThrottlingException, AcoAutomationThrottlingExceptionDict
from .aco_automation_throttling_exception_error import (
    AcoAutomationThrottlingExceptionError,
    AcoAutomationThrottlingExceptionErrorDict,
)
from .associate_accounts_request import AssociateAccountsRequest, AssociateAccountsRequestDict
from .associate_accounts_response import AssociateAccountsResponse, AssociateAccountsResponseDict
from .auto_scaling_group_configuration import AutoScalingGroupConfiguration, AutoScalingGroupConfigurationDict
from .auto_scaling_group_estimated_monthly_savings import (
    AutoScalingGroupEstimatedMonthlySavings,
    AutoScalingGroupEstimatedMonthlySavingsDict,
)
from .auto_scaling_group_recommendation import AutoScalingGroupRecommendation, AutoScalingGroupRecommendationDict
from .auto_scaling_group_recommendation_option import (
    AutoScalingGroupRecommendationOption,
    AutoScalingGroupRecommendationOptionDict,
)
from .auto_scaling_group_savings_opportunity_after_discounts import (
    AutoScalingGroupSavingsOpportunityAfterDiscounts,
    AutoScalingGroupSavingsOpportunityAfterDiscountsDict,
)
from .automation_event import AutomationEvent, AutomationEventDict
from .automation_event_filter import AutomationEventFilter, AutomationEventFilterDict
from .automation_event_step import AutomationEventStep, AutomationEventStepDict
from .automation_event_summary import AutomationEventSummary, AutomationEventSummaryDict
from .automation_rule import AutomationRule, AutomationRuleDict
from .container_configuration import ContainerConfiguration, ContainerConfigurationDict
from .container_recommendation import ContainerRecommendation, ContainerRecommendationDict
from .create_automation_rule_request import CreateAutomationRuleRequest, CreateAutomationRuleRequestDict
from .create_automation_rule_response import CreateAutomationRuleResponse, CreateAutomationRuleResponseDict
from .criteria import Criteria, CriteriaDict
from .current_performance_risk_ratings import CurrentPerformanceRiskRatings, CurrentPerformanceRiskRatingsDict
from .customizable_metric_parameters import CustomizableMetricParameters, CustomizableMetricParametersDict
from .db_storage_configuration import DbStorageConfiguration, DbStorageConfigurationDict
from .delete_automation_rule_request import DeleteAutomationRuleRequest, DeleteAutomationRuleRequestDict
from .delete_recommendation_preferences_request import (
    DeleteRecommendationPreferencesRequest,
    DeleteRecommendationPreferencesRequestDict,
)
from .describe_recommendation_export_jobs_request import (
    DescribeRecommendationExportJobsRequest,
    DescribeRecommendationExportJobsRequestDict,
)
from .describe_recommendation_export_jobs_response import (
    DescribeRecommendationExportJobsResponse,
    DescribeRecommendationExportJobsResponseDict,
)
from .disassociate_accounts_request import DisassociateAccountsRequest, DisassociateAccountsRequestDict
from .disassociate_accounts_response import DisassociateAccountsResponse, DisassociateAccountsResponseDict
from .double_criteria_condition import DoubleCriteriaCondition, DoubleCriteriaConditionDict
from .ebs_effective_recommendation_preferences import (
    EbsEffectiveRecommendationPreferences,
    EbsEffectiveRecommendationPreferencesDict,
)
from .ebs_estimated_monthly_savings import EbsEstimatedMonthlySavings, EbsEstimatedMonthlySavingsDict
from .ebs_filter import EbsFilter, EbsFilterDict
from .ebs_savings_estimation_mode import EbsSavingsEstimationMode, EbsSavingsEstimationModeDict
from .ebs_savings_opportunity_after_discounts import (
    EbsSavingsOpportunityAfterDiscounts,
    EbsSavingsOpportunityAfterDiscountsDict,
)
from .ebs_utilization_metric import EbsUtilizationMetric, EbsUtilizationMetricDict
from .ebs_volume import EbsVolume, EbsVolumeDict
from .ebs_volume_configuration import EbsVolumeConfiguration, EbsVolumeConfigurationDict
from .ecs_effective_recommendation_preferences import (
    EcsEffectiveRecommendationPreferences,
    EcsEffectiveRecommendationPreferencesDict,
)
from .ecs_estimated_monthly_savings import EcsEstimatedMonthlySavings, EcsEstimatedMonthlySavingsDict
from .ecs_savings_estimation_mode import EcsSavingsEstimationMode, EcsSavingsEstimationModeDict
from .ecs_savings_opportunity_after_discounts import (
    EcsSavingsOpportunityAfterDiscounts,
    EcsSavingsOpportunityAfterDiscountsDict,
)
from .ecs_service_projected_metric import EcsServiceProjectedMetric, EcsServiceProjectedMetricDict
from .ecs_service_projected_utilization_metric import (
    EcsServiceProjectedUtilizationMetric,
    EcsServiceProjectedUtilizationMetricDict,
)
from .ecs_service_recommendation import EcsServiceRecommendation, EcsServiceRecommendationDict
from .ecs_service_recommendation_filter import EcsServiceRecommendationFilter, EcsServiceRecommendationFilterDict
from .ecs_service_recommendation_option import EcsServiceRecommendationOption, EcsServiceRecommendationOptionDict
from .ecs_service_recommended_option_projected_metric import (
    EcsServiceRecommendedOptionProjectedMetric,
    EcsServiceRecommendedOptionProjectedMetricDict,
)
from .ecs_service_utilization_metric import EcsServiceUtilizationMetric, EcsServiceUtilizationMetricDict
from .effective_preferred_resource import EffectivePreferredResource, EffectivePreferredResourceDict
from .effective_recommendation_preferences import (
    EffectiveRecommendationPreferences,
    EffectiveRecommendationPreferencesDict,
)
from .enrollment_filter import EnrollmentFilter, EnrollmentFilterDict
from .estimated_monthly_savings import EstimatedMonthlySavings, EstimatedMonthlySavingsDict
from .export_auto_scaling_group_recommendations_request import (
    ExportAutoScalingGroupRecommendationsRequest,
    ExportAutoScalingGroupRecommendationsRequestDict,
)
from .export_auto_scaling_group_recommendations_response import (
    ExportAutoScalingGroupRecommendationsResponse,
    ExportAutoScalingGroupRecommendationsResponseDict,
)
from .export_destination import ExportDestination, ExportDestinationDict
from .export_ebs_volume_recommendations_request import (
    ExportEbsVolumeRecommendationsRequest,
    ExportEbsVolumeRecommendationsRequestDict,
)
from .export_ebs_volume_recommendations_response import (
    ExportEbsVolumeRecommendationsResponse,
    ExportEbsVolumeRecommendationsResponseDict,
)
from .export_ec2_instance_recommendations_request import (
    ExportEc2InstanceRecommendationsRequest,
    ExportEc2InstanceRecommendationsRequestDict,
)
from .export_ec2_instance_recommendations_response import (
    ExportEc2InstanceRecommendationsResponse,
    ExportEc2InstanceRecommendationsResponseDict,
)
from .export_ecs_service_recommendations_request import (
    ExportEcsServiceRecommendationsRequest,
    ExportEcsServiceRecommendationsRequestDict,
)
from .export_ecs_service_recommendations_response import (
    ExportEcsServiceRecommendationsResponse,
    ExportEcsServiceRecommendationsResponseDict,
)
from .export_idle_recommendations_request import ExportIdleRecommendationsRequest, ExportIdleRecommendationsRequestDict
from .export_idle_recommendations_response import (
    ExportIdleRecommendationsResponse,
    ExportIdleRecommendationsResponseDict,
)
from .export_lambda_function_recommendations_request import (
    ExportLambdaFunctionRecommendationsRequest,
    ExportLambdaFunctionRecommendationsRequestDict,
)
from .export_lambda_function_recommendations_response import (
    ExportLambdaFunctionRecommendationsResponse,
    ExportLambdaFunctionRecommendationsResponseDict,
)
from .export_license_recommendations_request import (
    ExportLicenseRecommendationsRequest,
    ExportLicenseRecommendationsRequestDict,
)
from .export_license_recommendations_response import (
    ExportLicenseRecommendationsResponse,
    ExportLicenseRecommendationsResponseDict,
)
from .export_rds_database_recommendations_request import (
    ExportRdsDatabaseRecommendationsRequest,
    ExportRdsDatabaseRecommendationsRequestDict,
)
from .export_rds_database_recommendations_response import (
    ExportRdsDatabaseRecommendationsResponse,
    ExportRdsDatabaseRecommendationsResponseDict,
)
from .external_metric_status import ExternalMetricStatus, ExternalMetricStatusDict
from .external_metrics_preference import ExternalMetricsPreference, ExternalMetricsPreferenceDict
from .filter import Filter, FilterDict
from .get_auto_scaling_group_recommendations_request import (
    GetAutoScalingGroupRecommendationsRequest,
    GetAutoScalingGroupRecommendationsRequestDict,
)
from .get_auto_scaling_group_recommendations_response import (
    GetAutoScalingGroupRecommendationsResponse,
    GetAutoScalingGroupRecommendationsResponseDict,
)
from .get_automation_event_request import GetAutomationEventRequest, GetAutomationEventRequestDict
from .get_automation_event_response import GetAutomationEventResponse, GetAutomationEventResponseDict
from .get_automation_rule_request import GetAutomationRuleRequest, GetAutomationRuleRequestDict
from .get_automation_rule_response import GetAutomationRuleResponse, GetAutomationRuleResponseDict
from .get_ebs_volume_recommendations_request import (
    GetEbsVolumeRecommendationsRequest,
    GetEbsVolumeRecommendationsRequestDict,
)
from .get_ebs_volume_recommendations_response import (
    GetEbsVolumeRecommendationsResponse,
    GetEbsVolumeRecommendationsResponseDict,
)
from .get_ec2_instance_recommendations_request import (
    GetEc2InstanceRecommendationsRequest,
    GetEc2InstanceRecommendationsRequestDict,
)
from .get_ec2_instance_recommendations_response import (
    GetEc2InstanceRecommendationsResponse,
    GetEc2InstanceRecommendationsResponseDict,
)
from .get_ec2_recommendation_projected_metrics_request import (
    GetEc2RecommendationProjectedMetricsRequest,
    GetEc2RecommendationProjectedMetricsRequestDict,
)
from .get_ec2_recommendation_projected_metrics_response import (
    GetEc2RecommendationProjectedMetricsResponse,
    GetEc2RecommendationProjectedMetricsResponseDict,
)
from .get_ecs_service_recommendation_projected_metrics_request import (
    GetEcsServiceRecommendationProjectedMetricsRequest,
    GetEcsServiceRecommendationProjectedMetricsRequestDict,
)
from .get_ecs_service_recommendation_projected_metrics_response import (
    GetEcsServiceRecommendationProjectedMetricsResponse,
    GetEcsServiceRecommendationProjectedMetricsResponseDict,
)
from .get_ecs_service_recommendations_request import (
    GetEcsServiceRecommendationsRequest,
    GetEcsServiceRecommendationsRequestDict,
)
from .get_ecs_service_recommendations_response import (
    GetEcsServiceRecommendationsResponse,
    GetEcsServiceRecommendationsResponseDict,
)
from .get_effective_recommendation_preferences_request import (
    GetEffectiveRecommendationPreferencesRequest,
    GetEffectiveRecommendationPreferencesRequestDict,
)
from .get_effective_recommendation_preferences_response import (
    GetEffectiveRecommendationPreferencesResponse,
    GetEffectiveRecommendationPreferencesResponseDict,
)
from .get_enrollment_configuration_response import (
    GetEnrollmentConfigurationResponse,
    GetEnrollmentConfigurationResponseDict,
)
from .get_enrollment_status_response import GetEnrollmentStatusResponse, GetEnrollmentStatusResponseDict
from .get_enrollment_statuses_for_organization_request import (
    GetEnrollmentStatusesForOrganizationRequest,
    GetEnrollmentStatusesForOrganizationRequestDict,
)
from .get_enrollment_statuses_for_organization_response import (
    GetEnrollmentStatusesForOrganizationResponse,
    GetEnrollmentStatusesForOrganizationResponseDict,
)
from .get_idle_recommendations_request import GetIdleRecommendationsRequest, GetIdleRecommendationsRequestDict
from .get_idle_recommendations_response import GetIdleRecommendationsResponse, GetIdleRecommendationsResponseDict
from .get_lambda_function_recommendations_request import (
    GetLambdaFunctionRecommendationsRequest,
    GetLambdaFunctionRecommendationsRequestDict,
)
from .get_lambda_function_recommendations_response import (
    GetLambdaFunctionRecommendationsResponse,
    GetLambdaFunctionRecommendationsResponseDict,
)
from .get_license_recommendations_request import GetLicenseRecommendationsRequest, GetLicenseRecommendationsRequestDict
from .get_license_recommendations_response import (
    GetLicenseRecommendationsResponse,
    GetLicenseRecommendationsResponseDict,
)
from .get_rds_database_recommendation_projected_metrics_request import (
    GetRdsDatabaseRecommendationProjectedMetricsRequest,
    GetRdsDatabaseRecommendationProjectedMetricsRequestDict,
)
from .get_rds_database_recommendation_projected_metrics_response import (
    GetRdsDatabaseRecommendationProjectedMetricsResponse,
    GetRdsDatabaseRecommendationProjectedMetricsResponseDict,
)
from .get_rds_database_recommendations_request import (
    GetRdsDatabaseRecommendationsRequest,
    GetRdsDatabaseRecommendationsRequestDict,
)
from .get_rds_database_recommendations_response import (
    GetRdsDatabaseRecommendationsResponse,
    GetRdsDatabaseRecommendationsResponseDict,
)
from .get_recommendation_error import GetRecommendationError, GetRecommendationErrorDict
from .get_recommendation_preferences_request import (
    GetRecommendationPreferencesRequest,
    GetRecommendationPreferencesRequestDict,
)
from .get_recommendation_preferences_response import (
    GetRecommendationPreferencesResponse,
    GetRecommendationPreferencesResponseDict,
)
from .get_recommendation_summaries_request import (
    GetRecommendationSummariesRequest,
    GetRecommendationSummariesRequestDict,
)
from .get_recommendation_summaries_response import (
    GetRecommendationSummariesResponse,
    GetRecommendationSummariesResponseDict,
)
from .gpu import Gpu, GpuDict
from .gpu_info import GpuInfo, GpuInfoDict
from .idempotency_token_in_use_exception import IdempotencyTokenInUseException, IdempotencyTokenInUseExceptionDict
from .idempotency_token_in_use_exception_error import (
    IdempotencyTokenInUseExceptionError,
    IdempotencyTokenInUseExceptionErrorDict,
)
from .idle_dimension import IdleDimension, IdleDimensionDict
from .idle_estimated_monthly_savings import IdleEstimatedMonthlySavings, IdleEstimatedMonthlySavingsDict
from .idle_recommendation import IdleRecommendation, IdleRecommendationDict
from .idle_recommendation_error import IdleRecommendationError, IdleRecommendationErrorDict
from .idle_recommendation_filter import IdleRecommendationFilter, IdleRecommendationFilterDict
from .idle_savings_opportunity import IdleSavingsOpportunity, IdleSavingsOpportunityDict
from .idle_savings_opportunity_after_discounts import (
    IdleSavingsOpportunityAfterDiscounts,
    IdleSavingsOpportunityAfterDiscountsDict,
)
from .idle_summary import IdleSummary, IdleSummaryDict
from .idle_utilization_metric import IdleUtilizationMetric, IdleUtilizationMetricDict
from .inferred_workload_saving import InferredWorkloadSaving, InferredWorkloadSavingDict
from .instance_estimated_monthly_savings import InstanceEstimatedMonthlySavings, InstanceEstimatedMonthlySavingsDict
from .instance_recommendation import InstanceRecommendation, InstanceRecommendationDict
from .instance_recommendation_option import InstanceRecommendationOption, InstanceRecommendationOptionDict
from .instance_savings_estimation_mode import InstanceSavingsEstimationMode, InstanceSavingsEstimationModeDict
from .instance_savings_opportunity_after_discounts import (
    InstanceSavingsOpportunityAfterDiscounts,
    InstanceSavingsOpportunityAfterDiscountsDict,
)
from .integer_criteria_condition import IntegerCriteriaCondition, IntegerCriteriaConditionDict
from .internal_server_exception import InternalServerException, InternalServerExceptionDict
from .internal_server_exception_error import InternalServerExceptionError, InternalServerExceptionErrorDict
from .invalid_parameter_value_exception import InvalidParameterValueException, InvalidParameterValueExceptionDict
from .invalid_parameter_value_exception_error import (
    InvalidParameterValueExceptionError,
    InvalidParameterValueExceptionErrorDict,
)
from .job_filter import JobFilter, JobFilterDict
from .lambda_effective_recommendation_preferences import (
    LambdaEffectiveRecommendationPreferences,
    LambdaEffectiveRecommendationPreferencesDict,
)
from .lambda_estimated_monthly_savings import LambdaEstimatedMonthlySavings, LambdaEstimatedMonthlySavingsDict
from .lambda_function_memory_projected_metric import (
    LambdaFunctionMemoryProjectedMetric,
    LambdaFunctionMemoryProjectedMetricDict,
)
from .lambda_function_memory_recommendation_option import (
    LambdaFunctionMemoryRecommendationOption,
    LambdaFunctionMemoryRecommendationOptionDict,
)
from .lambda_function_recommendation import LambdaFunctionRecommendation, LambdaFunctionRecommendationDict
from .lambda_function_recommendation_filter import (
    LambdaFunctionRecommendationFilter,
    LambdaFunctionRecommendationFilterDict,
)
from .lambda_function_utilization_metric import LambdaFunctionUtilizationMetric, LambdaFunctionUtilizationMetricDict
from .lambda_savings_estimation_mode import LambdaSavingsEstimationMode, LambdaSavingsEstimationModeDict
from .lambda_savings_opportunity_after_discounts import (
    LambdaSavingsOpportunityAfterDiscounts,
    LambdaSavingsOpportunityAfterDiscountsDict,
)
from .license_configuration import LicenseConfiguration, LicenseConfigurationDict
from .license_recommendation import LicenseRecommendation, LicenseRecommendationDict
from .license_recommendation_filter import LicenseRecommendationFilter, LicenseRecommendationFilterDict
from .license_recommendation_option import LicenseRecommendationOption, LicenseRecommendationOptionDict
from .list_accounts_request import ListAccountsRequest, ListAccountsRequestDict
from .list_accounts_response import ListAccountsResponse, ListAccountsResponseDict
from .list_automation_event_steps_request import ListAutomationEventStepsRequest, ListAutomationEventStepsRequestDict
from .list_automation_event_steps_response import ListAutomationEventStepsResponse, ListAutomationEventStepsResponseDict
from .list_automation_event_summaries_request import (
    ListAutomationEventSummariesRequest,
    ListAutomationEventSummariesRequestDict,
)
from .list_automation_event_summaries_response import (
    ListAutomationEventSummariesResponse,
    ListAutomationEventSummariesResponseDict,
)
from .list_automation_events_request import ListAutomationEventsRequest, ListAutomationEventsRequestDict
from .list_automation_events_response import ListAutomationEventsResponse, ListAutomationEventsResponseDict
from .list_automation_rule_preview_request import ListAutomationRulePreviewRequest, ListAutomationRulePreviewRequestDict
from .list_automation_rule_preview_response import (
    ListAutomationRulePreviewResponse,
    ListAutomationRulePreviewResponseDict,
)
from .list_automation_rule_preview_summaries_request import (
    ListAutomationRulePreviewSummariesRequest,
    ListAutomationRulePreviewSummariesRequestDict,
)
from .list_automation_rule_preview_summaries_response import (
    ListAutomationRulePreviewSummariesResponse,
    ListAutomationRulePreviewSummariesResponseDict,
)
from .list_automation_rules_request import ListAutomationRulesRequest, ListAutomationRulesRequestDict
from .list_automation_rules_response import ListAutomationRulesResponse, ListAutomationRulesResponseDict
from .list_recommended_action_summaries_request import (
    ListRecommendedActionSummariesRequest,
    ListRecommendedActionSummariesRequestDict,
)
from .list_recommended_action_summaries_response import (
    ListRecommendedActionSummariesResponse,
    ListRecommendedActionSummariesResponseDict,
)
from .list_recommended_actions_request import ListRecommendedActionsRequest, ListRecommendedActionsRequestDict
from .list_recommended_actions_response import ListRecommendedActionsResponse, ListRecommendedActionsResponseDict
from .list_tags_for_resource_request import ListTagsForResourceRequest, ListTagsForResourceRequestDict
from .list_tags_for_resource_response import ListTagsForResourceResponse, ListTagsForResourceResponseDict
from .memory_size_configuration import MemorySizeConfiguration, MemorySizeConfigurationDict
from .metric_source import MetricSource, MetricSourceDict
from .order_by import OrderBy, OrderByDict
from .organization_configuration import OrganizationConfiguration, OrganizationConfigurationDict
from .organization_scope import OrganizationScope, OrganizationScopeDict
from .preferred_resource import PreferredResource, PreferredResourceDict
from .preview_result import PreviewResult, PreviewResultDict
from .preview_result_summary import PreviewResultSummary, PreviewResultSummaryDict
from .projected_metric import ProjectedMetric, ProjectedMetricDict
from .put_recommendation_preferences_request import (
    PutRecommendationPreferencesRequest,
    PutRecommendationPreferencesRequestDict,
)
from .rds_database_projected_metric import RdsDatabaseProjectedMetric, RdsDatabaseProjectedMetricDict
from .rds_database_recommended_option_projected_metric import (
    RdsDatabaseRecommendedOptionProjectedMetric,
    RdsDatabaseRecommendedOptionProjectedMetricDict,
)
from .rds_effective_recommendation_preferences import (
    RdsEffectiveRecommendationPreferences,
    RdsEffectiveRecommendationPreferencesDict,
)
from .rds_instance_estimated_monthly_savings import (
    RdsInstanceEstimatedMonthlySavings,
    RdsInstanceEstimatedMonthlySavingsDict,
)
from .rds_instance_savings_opportunity_after_discounts import (
    RdsInstanceSavingsOpportunityAfterDiscounts,
    RdsInstanceSavingsOpportunityAfterDiscountsDict,
)
from .rds_savings_estimation_mode import RdsSavingsEstimationMode, RdsSavingsEstimationModeDict
from .rds_storage_estimated_monthly_savings import (
    RdsStorageEstimatedMonthlySavings,
    RdsStorageEstimatedMonthlySavingsDict,
)
from .rds_storage_savings_opportunity_after_discounts import (
    RdsStorageSavingsOpportunityAfterDiscounts,
    RdsStorageSavingsOpportunityAfterDiscountsDict,
)
from .rdsdb_instance_recommendation_option import (
    RdsdbInstanceRecommendationOption,
    RdsdbInstanceRecommendationOptionDict,
)
from .rdsdb_recommendation import RdsdbRecommendation, RdsdbRecommendationDict
from .rdsdb_recommendation_filter import RdsdbRecommendationFilter, RdsdbRecommendationFilterDict
from .rdsdb_storage_recommendation_option import RdsdbStorageRecommendationOption, RdsdbStorageRecommendationOptionDict
from .rdsdb_utilization_metric import RdsdbUtilizationMetric, RdsdbUtilizationMetricDict
from .reason_code_summary import ReasonCodeSummary, ReasonCodeSummaryDict
from .recommendation_export_job import RecommendationExportJob, RecommendationExportJobDict
from .recommendation_preferences import RecommendationPreferences, RecommendationPreferencesDict
from .recommendation_preferences_detail import RecommendationPreferencesDetail, RecommendationPreferencesDetailDict
from .recommendation_source import RecommendationSource, RecommendationSourceDict
from .recommendation_summary import RecommendationSummary, RecommendationSummaryDict
from .recommended_action import RecommendedAction, RecommendedActionDict
from .recommended_action_filter import RecommendedActionFilter, RecommendedActionFilterDict
from .recommended_action_summary import RecommendedActionSummary, RecommendedActionSummaryDict
from .recommended_action_total import RecommendedActionTotal, RecommendedActionTotalDict
from .recommended_option_projected_metric import RecommendedOptionProjectedMetric, RecommendedOptionProjectedMetricDict
from .resource_details import ResourceDetails, ResourceDetailsDict
from .resource_not_found_exception import ResourceNotFoundException, ResourceNotFoundExceptionDict
from .resource_not_found_exception_error import ResourceNotFoundExceptionError, ResourceNotFoundExceptionErrorDict
from .resource_tags_criteria_condition import ResourceTagsCriteriaCondition, ResourceTagsCriteriaConditionDict
from .rollback_automation_event_request import RollbackAutomationEventRequest, RollbackAutomationEventRequestDict
from .rollback_automation_event_response import RollbackAutomationEventResponse, RollbackAutomationEventResponseDict
from .rule_preview_total import RulePreviewTotal, RulePreviewTotalDict
from .s3_destination import S3Destination, S3DestinationDict
from .s3_destination_config import S3DestinationConfig, S3DestinationConfigDict
from .savings_opportunity import SavingsOpportunity, SavingsOpportunityDict
from .schedule import Schedule, ScheduleDict
from .scope import Scope, ScopeDict
from .service_configuration import ServiceConfiguration, ServiceConfigurationDict
from .service_quota_exceeded_exception import ServiceQuotaExceededException, ServiceQuotaExceededExceptionDict
from .service_quota_exceeded_exception_error import (
    ServiceQuotaExceededExceptionError,
    ServiceQuotaExceededExceptionErrorDict,
)
from .service_unavailable_exception import ServiceUnavailableException, ServiceUnavailableExceptionDict
from .service_unavailable_exception_error import ServiceUnavailableExceptionError, ServiceUnavailableExceptionErrorDict
from .start_automation_event_request import StartAutomationEventRequest, StartAutomationEventRequestDict
from .start_automation_event_response import StartAutomationEventResponse, StartAutomationEventResponseDict
from .string_criteria_condition import StringCriteriaCondition, StringCriteriaConditionDict
from .summary import Summary, SummaryDict
from .summary_dimension import SummaryDimension, SummaryDimensionDict
from .summary_totals import SummaryTotals, SummaryTotalsDict
from .tag_model import TagModel, TagModelDict
from .tag_resource_request import TagResourceRequest, TagResourceRequestDict
from .throttling_exception import ThrottlingException, ThrottlingExceptionDict
from .throttling_exception_error import ThrottlingExceptionError, ThrottlingExceptionErrorDict
from .time_period import TimePeriod, TimePeriodDict
from .untag_resource_request import UntagResourceRequest, UntagResourceRequestDict
from .update_automation_rule_request import UpdateAutomationRuleRequest, UpdateAutomationRuleRequestDict
from .update_automation_rule_response import UpdateAutomationRuleResponse, UpdateAutomationRuleResponseDict
from .update_enrollment_configuration_request import (
    UpdateEnrollmentConfigurationRequest,
    UpdateEnrollmentConfigurationRequestDict,
)
from .update_enrollment_configuration_response import (
    UpdateEnrollmentConfigurationResponse,
    UpdateEnrollmentConfigurationResponseDict,
)
from .update_enrollment_status_request import UpdateEnrollmentStatusRequest, UpdateEnrollmentStatusRequestDict
from .update_enrollment_status_response import UpdateEnrollmentStatusResponse, UpdateEnrollmentStatusResponseDict
from .utilization_metric import UtilizationMetric, UtilizationMetricDict
from .utilization_preference import UtilizationPreference, UtilizationPreferenceDict
from .volume_configuration import VolumeConfiguration, VolumeConfigurationDict
from .volume_recommendation import VolumeRecommendation, VolumeRecommendationDict
from .volume_recommendation_option import VolumeRecommendationOption, VolumeRecommendationOptionDict

__all__ = [
    "enums",
    "AccessDeniedException",
    "AccessDeniedExceptionDict",
    "AccessDeniedExceptionError",
    "AccessDeniedExceptionErrorDict",
    "AccountEnrollmentStatus",
    "AccountEnrollmentStatusDict",
    "AccountInfo",
    "AccountInfoDict",
    "AcoAutomationEstimatedMonthlySavings",
    "AcoAutomationEstimatedMonthlySavingsDict",
    "AcoAutomationFilter",
    "AcoAutomationFilterDict",
    "AcoAutomationTag",
    "AcoAutomationTagDict",
    "AcoAutomationThrottlingException",
    "AcoAutomationThrottlingExceptionDict",
    "AcoAutomationThrottlingExceptionError",
    "AcoAutomationThrottlingExceptionErrorDict",
    "AssociateAccountsRequest",
    "AssociateAccountsRequestDict",
    "AssociateAccountsResponse",
    "AssociateAccountsResponseDict",
    "AutoScalingGroupConfiguration",
    "AutoScalingGroupConfigurationDict",
    "AutoScalingGroupEstimatedMonthlySavings",
    "AutoScalingGroupEstimatedMonthlySavingsDict",
    "AutoScalingGroupRecommendation",
    "AutoScalingGroupRecommendationDict",
    "AutoScalingGroupRecommendationOption",
    "AutoScalingGroupRecommendationOptionDict",
    "AutoScalingGroupSavingsOpportunityAfterDiscounts",
    "AutoScalingGroupSavingsOpportunityAfterDiscountsDict",
    "AutomationEvent",
    "AutomationEventDict",
    "AutomationEventFilter",
    "AutomationEventFilterDict",
    "AutomationEventStep",
    "AutomationEventStepDict",
    "AutomationEventSummary",
    "AutomationEventSummaryDict",
    "AutomationRule",
    "AutomationRuleDict",
    "ContainerConfiguration",
    "ContainerConfigurationDict",
    "ContainerRecommendation",
    "ContainerRecommendationDict",
    "CreateAutomationRuleRequest",
    "CreateAutomationRuleRequestDict",
    "CreateAutomationRuleResponse",
    "CreateAutomationRuleResponseDict",
    "Criteria",
    "CriteriaDict",
    "CurrentPerformanceRiskRatings",
    "CurrentPerformanceRiskRatingsDict",
    "CustomizableMetricParameters",
    "CustomizableMetricParametersDict",
    "DbStorageConfiguration",
    "DbStorageConfigurationDict",
    "DeleteAutomationRuleRequest",
    "DeleteAutomationRuleRequestDict",
    "DeleteRecommendationPreferencesRequest",
    "DeleteRecommendationPreferencesRequestDict",
    "DescribeRecommendationExportJobsRequest",
    "DescribeRecommendationExportJobsRequestDict",
    "DescribeRecommendationExportJobsResponse",
    "DescribeRecommendationExportJobsResponseDict",
    "DisassociateAccountsRequest",
    "DisassociateAccountsRequestDict",
    "DisassociateAccountsResponse",
    "DisassociateAccountsResponseDict",
    "DoubleCriteriaCondition",
    "DoubleCriteriaConditionDict",
    "EbsEffectiveRecommendationPreferences",
    "EbsEffectiveRecommendationPreferencesDict",
    "EbsEstimatedMonthlySavings",
    "EbsEstimatedMonthlySavingsDict",
    "EbsFilter",
    "EbsFilterDict",
    "EbsSavingsEstimationMode",
    "EbsSavingsEstimationModeDict",
    "EbsSavingsOpportunityAfterDiscounts",
    "EbsSavingsOpportunityAfterDiscountsDict",
    "EbsUtilizationMetric",
    "EbsUtilizationMetricDict",
    "EbsVolume",
    "EbsVolumeConfiguration",
    "EbsVolumeConfigurationDict",
    "EbsVolumeDict",
    "EcsEffectiveRecommendationPreferences",
    "EcsEffectiveRecommendationPreferencesDict",
    "EcsEstimatedMonthlySavings",
    "EcsEstimatedMonthlySavingsDict",
    "EcsSavingsEstimationMode",
    "EcsSavingsEstimationModeDict",
    "EcsSavingsOpportunityAfterDiscounts",
    "EcsSavingsOpportunityAfterDiscountsDict",
    "EcsServiceProjectedMetric",
    "EcsServiceProjectedMetricDict",
    "EcsServiceProjectedUtilizationMetric",
    "EcsServiceProjectedUtilizationMetricDict",
    "EcsServiceRecommendation",
    "EcsServiceRecommendationDict",
    "EcsServiceRecommendationFilter",
    "EcsServiceRecommendationFilterDict",
    "EcsServiceRecommendationOption",
    "EcsServiceRecommendationOptionDict",
    "EcsServiceRecommendedOptionProjectedMetric",
    "EcsServiceRecommendedOptionProjectedMetricDict",
    "EcsServiceUtilizationMetric",
    "EcsServiceUtilizationMetricDict",
    "EffectivePreferredResource",
    "EffectivePreferredResourceDict",
    "EffectiveRecommendationPreferences",
    "EffectiveRecommendationPreferencesDict",
    "EnrollmentFilter",
    "EnrollmentFilterDict",
    "EstimatedMonthlySavings",
    "EstimatedMonthlySavingsDict",
    "ExportAutoScalingGroupRecommendationsRequest",
    "ExportAutoScalingGroupRecommendationsRequestDict",
    "ExportAutoScalingGroupRecommendationsResponse",
    "ExportAutoScalingGroupRecommendationsResponseDict",
    "ExportDestination",
    "ExportDestinationDict",
    "ExportEbsVolumeRecommendationsRequest",
    "ExportEbsVolumeRecommendationsRequestDict",
    "ExportEbsVolumeRecommendationsResponse",
    "ExportEbsVolumeRecommendationsResponseDict",
    "ExportEc2InstanceRecommendationsRequest",
    "ExportEc2InstanceRecommendationsRequestDict",
    "ExportEc2InstanceRecommendationsResponse",
    "ExportEc2InstanceRecommendationsResponseDict",
    "ExportEcsServiceRecommendationsRequest",
    "ExportEcsServiceRecommendationsRequestDict",
    "ExportEcsServiceRecommendationsResponse",
    "ExportEcsServiceRecommendationsResponseDict",
    "ExportIdleRecommendationsRequest",
    "ExportIdleRecommendationsRequestDict",
    "ExportIdleRecommendationsResponse",
    "ExportIdleRecommendationsResponseDict",
    "ExportLambdaFunctionRecommendationsRequest",
    "ExportLambdaFunctionRecommendationsRequestDict",
    "ExportLambdaFunctionRecommendationsResponse",
    "ExportLambdaFunctionRecommendationsResponseDict",
    "ExportLicenseRecommendationsRequest",
    "ExportLicenseRecommendationsRequestDict",
    "ExportLicenseRecommendationsResponse",
    "ExportLicenseRecommendationsResponseDict",
    "ExportRdsDatabaseRecommendationsRequest",
    "ExportRdsDatabaseRecommendationsRequestDict",
    "ExportRdsDatabaseRecommendationsResponse",
    "ExportRdsDatabaseRecommendationsResponseDict",
    "ExternalMetricStatus",
    "ExternalMetricStatusDict",
    "ExternalMetricsPreference",
    "ExternalMetricsPreferenceDict",
    "Filter",
    "FilterDict",
    "GetAutoScalingGroupRecommendationsRequest",
    "GetAutoScalingGroupRecommendationsRequestDict",
    "GetAutoScalingGroupRecommendationsResponse",
    "GetAutoScalingGroupRecommendationsResponseDict",
    "GetAutomationEventRequest",
    "GetAutomationEventRequestDict",
    "GetAutomationEventResponse",
    "GetAutomationEventResponseDict",
    "GetAutomationRuleRequest",
    "GetAutomationRuleRequestDict",
    "GetAutomationRuleResponse",
    "GetAutomationRuleResponseDict",
    "GetEbsVolumeRecommendationsRequest",
    "GetEbsVolumeRecommendationsRequestDict",
    "GetEbsVolumeRecommendationsResponse",
    "GetEbsVolumeRecommendationsResponseDict",
    "GetEc2InstanceRecommendationsRequest",
    "GetEc2InstanceRecommendationsRequestDict",
    "GetEc2InstanceRecommendationsResponse",
    "GetEc2InstanceRecommendationsResponseDict",
    "GetEc2RecommendationProjectedMetricsRequest",
    "GetEc2RecommendationProjectedMetricsRequestDict",
    "GetEc2RecommendationProjectedMetricsResponse",
    "GetEc2RecommendationProjectedMetricsResponseDict",
    "GetEcsServiceRecommendationProjectedMetricsRequest",
    "GetEcsServiceRecommendationProjectedMetricsRequestDict",
    "GetEcsServiceRecommendationProjectedMetricsResponse",
    "GetEcsServiceRecommendationProjectedMetricsResponseDict",
    "GetEcsServiceRecommendationsRequest",
    "GetEcsServiceRecommendationsRequestDict",
    "GetEcsServiceRecommendationsResponse",
    "GetEcsServiceRecommendationsResponseDict",
    "GetEffectiveRecommendationPreferencesRequest",
    "GetEffectiveRecommendationPreferencesRequestDict",
    "GetEffectiveRecommendationPreferencesResponse",
    "GetEffectiveRecommendationPreferencesResponseDict",
    "GetEnrollmentConfigurationResponse",
    "GetEnrollmentConfigurationResponseDict",
    "GetEnrollmentStatusResponse",
    "GetEnrollmentStatusResponseDict",
    "GetEnrollmentStatusesForOrganizationRequest",
    "GetEnrollmentStatusesForOrganizationRequestDict",
    "GetEnrollmentStatusesForOrganizationResponse",
    "GetEnrollmentStatusesForOrganizationResponseDict",
    "GetIdleRecommendationsRequest",
    "GetIdleRecommendationsRequestDict",
    "GetIdleRecommendationsResponse",
    "GetIdleRecommendationsResponseDict",
    "GetLambdaFunctionRecommendationsRequest",
    "GetLambdaFunctionRecommendationsRequestDict",
    "GetLambdaFunctionRecommendationsResponse",
    "GetLambdaFunctionRecommendationsResponseDict",
    "GetLicenseRecommendationsRequest",
    "GetLicenseRecommendationsRequestDict",
    "GetLicenseRecommendationsResponse",
    "GetLicenseRecommendationsResponseDict",
    "GetRdsDatabaseRecommendationProjectedMetricsRequest",
    "GetRdsDatabaseRecommendationProjectedMetricsRequestDict",
    "GetRdsDatabaseRecommendationProjectedMetricsResponse",
    "GetRdsDatabaseRecommendationProjectedMetricsResponseDict",
    "GetRdsDatabaseRecommendationsRequest",
    "GetRdsDatabaseRecommendationsRequestDict",
    "GetRdsDatabaseRecommendationsResponse",
    "GetRdsDatabaseRecommendationsResponseDict",
    "GetRecommendationError",
    "GetRecommendationErrorDict",
    "GetRecommendationPreferencesRequest",
    "GetRecommendationPreferencesRequestDict",
    "GetRecommendationPreferencesResponse",
    "GetRecommendationPreferencesResponseDict",
    "GetRecommendationSummariesRequest",
    "GetRecommendationSummariesRequestDict",
    "GetRecommendationSummariesResponse",
    "GetRecommendationSummariesResponseDict",
    "Gpu",
    "GpuDict",
    "GpuInfo",
    "GpuInfoDict",
    "IdempotencyTokenInUseException",
    "IdempotencyTokenInUseExceptionDict",
    "IdempotencyTokenInUseExceptionError",
    "IdempotencyTokenInUseExceptionErrorDict",
    "IdleDimension",
    "IdleDimensionDict",
    "IdleEstimatedMonthlySavings",
    "IdleEstimatedMonthlySavingsDict",
    "IdleRecommendation",
    "IdleRecommendationDict",
    "IdleRecommendationError",
    "IdleRecommendationErrorDict",
    "IdleRecommendationFilter",
    "IdleRecommendationFilterDict",
    "IdleSavingsOpportunity",
    "IdleSavingsOpportunityAfterDiscounts",
    "IdleSavingsOpportunityAfterDiscountsDict",
    "IdleSavingsOpportunityDict",
    "IdleSummary",
    "IdleSummaryDict",
    "IdleUtilizationMetric",
    "IdleUtilizationMetricDict",
    "InferredWorkloadSaving",
    "InferredWorkloadSavingDict",
    "InstanceEstimatedMonthlySavings",
    "InstanceEstimatedMonthlySavingsDict",
    "InstanceRecommendation",
    "InstanceRecommendationDict",
    "InstanceRecommendationOption",
    "InstanceRecommendationOptionDict",
    "InstanceSavingsEstimationMode",
    "InstanceSavingsEstimationModeDict",
    "InstanceSavingsOpportunityAfterDiscounts",
    "InstanceSavingsOpportunityAfterDiscountsDict",
    "IntegerCriteriaCondition",
    "IntegerCriteriaConditionDict",
    "InternalServerException",
    "InternalServerExceptionDict",
    "InternalServerExceptionError",
    "InternalServerExceptionErrorDict",
    "InvalidParameterValueException",
    "InvalidParameterValueExceptionDict",
    "InvalidParameterValueExceptionError",
    "InvalidParameterValueExceptionErrorDict",
    "JobFilter",
    "JobFilterDict",
    "LambdaEffectiveRecommendationPreferences",
    "LambdaEffectiveRecommendationPreferencesDict",
    "LambdaEstimatedMonthlySavings",
    "LambdaEstimatedMonthlySavingsDict",
    "LambdaFunctionMemoryProjectedMetric",
    "LambdaFunctionMemoryProjectedMetricDict",
    "LambdaFunctionMemoryRecommendationOption",
    "LambdaFunctionMemoryRecommendationOptionDict",
    "LambdaFunctionRecommendation",
    "LambdaFunctionRecommendationDict",
    "LambdaFunctionRecommendationFilter",
    "LambdaFunctionRecommendationFilterDict",
    "LambdaFunctionUtilizationMetric",
    "LambdaFunctionUtilizationMetricDict",
    "LambdaSavingsEstimationMode",
    "LambdaSavingsEstimationModeDict",
    "LambdaSavingsOpportunityAfterDiscounts",
    "LambdaSavingsOpportunityAfterDiscountsDict",
    "LicenseConfiguration",
    "LicenseConfigurationDict",
    "LicenseRecommendation",
    "LicenseRecommendationDict",
    "LicenseRecommendationFilter",
    "LicenseRecommendationFilterDict",
    "LicenseRecommendationOption",
    "LicenseRecommendationOptionDict",
    "ListAccountsRequest",
    "ListAccountsRequestDict",
    "ListAccountsResponse",
    "ListAccountsResponseDict",
    "ListAutomationEventStepsRequest",
    "ListAutomationEventStepsRequestDict",
    "ListAutomationEventStepsResponse",
    "ListAutomationEventStepsResponseDict",
    "ListAutomationEventSummariesRequest",
    "ListAutomationEventSummariesRequestDict",
    "ListAutomationEventSummariesResponse",
    "ListAutomationEventSummariesResponseDict",
    "ListAutomationEventsRequest",
    "ListAutomationEventsRequestDict",
    "ListAutomationEventsResponse",
    "ListAutomationEventsResponseDict",
    "ListAutomationRulePreviewRequest",
    "ListAutomationRulePreviewRequestDict",
    "ListAutomationRulePreviewResponse",
    "ListAutomationRulePreviewResponseDict",
    "ListAutomationRulePreviewSummariesRequest",
    "ListAutomationRulePreviewSummariesRequestDict",
    "ListAutomationRulePreviewSummariesResponse",
    "ListAutomationRulePreviewSummariesResponseDict",
    "ListAutomationRulesRequest",
    "ListAutomationRulesRequestDict",
    "ListAutomationRulesResponse",
    "ListAutomationRulesResponseDict",
    "ListRecommendedActionSummariesRequest",
    "ListRecommendedActionSummariesRequestDict",
    "ListRecommendedActionSummariesResponse",
    "ListRecommendedActionSummariesResponseDict",
    "ListRecommendedActionsRequest",
    "ListRecommendedActionsRequestDict",
    "ListRecommendedActionsResponse",
    "ListRecommendedActionsResponseDict",
    "ListTagsForResourceRequest",
    "ListTagsForResourceRequestDict",
    "ListTagsForResourceResponse",
    "ListTagsForResourceResponseDict",
    "MemorySizeConfiguration",
    "MemorySizeConfigurationDict",
    "MetricSource",
    "MetricSourceDict",
    "OrderBy",
    "OrderByDict",
    "OrganizationConfiguration",
    "OrganizationConfigurationDict",
    "OrganizationScope",
    "OrganizationScopeDict",
    "PreferredResource",
    "PreferredResourceDict",
    "PreviewResult",
    "PreviewResultDict",
    "PreviewResultSummary",
    "PreviewResultSummaryDict",
    "ProjectedMetric",
    "ProjectedMetricDict",
    "PutRecommendationPreferencesRequest",
    "PutRecommendationPreferencesRequestDict",
    "RdsDatabaseProjectedMetric",
    "RdsDatabaseProjectedMetricDict",
    "RdsDatabaseRecommendedOptionProjectedMetric",
    "RdsDatabaseRecommendedOptionProjectedMetricDict",
    "RdsEffectiveRecommendationPreferences",
    "RdsEffectiveRecommendationPreferencesDict",
    "RdsInstanceEstimatedMonthlySavings",
    "RdsInstanceEstimatedMonthlySavingsDict",
    "RdsInstanceSavingsOpportunityAfterDiscounts",
    "RdsInstanceSavingsOpportunityAfterDiscountsDict",
    "RdsSavingsEstimationMode",
    "RdsSavingsEstimationModeDict",
    "RdsStorageEstimatedMonthlySavings",
    "RdsStorageEstimatedMonthlySavingsDict",
    "RdsStorageSavingsOpportunityAfterDiscounts",
    "RdsStorageSavingsOpportunityAfterDiscountsDict",
    "RdsdbInstanceRecommendationOption",
    "RdsdbInstanceRecommendationOptionDict",
    "RdsdbRecommendation",
    "RdsdbRecommendationDict",
    "RdsdbRecommendationFilter",
    "RdsdbRecommendationFilterDict",
    "RdsdbStorageRecommendationOption",
    "RdsdbStorageRecommendationOptionDict",
    "RdsdbUtilizationMetric",
    "RdsdbUtilizationMetricDict",
    "ReasonCodeSummary",
    "ReasonCodeSummaryDict",
    "RecommendationExportJob",
    "RecommendationExportJobDict",
    "RecommendationPreferences",
    "RecommendationPreferencesDetail",
    "RecommendationPreferencesDetailDict",
    "RecommendationPreferencesDict",
    "RecommendationSource",
    "RecommendationSourceDict",
    "RecommendationSummary",
    "RecommendationSummaryDict",
    "RecommendedAction",
    "RecommendedActionDict",
    "RecommendedActionFilter",
    "RecommendedActionFilterDict",
    "RecommendedActionSummary",
    "RecommendedActionSummaryDict",
    "RecommendedActionTotal",
    "RecommendedActionTotalDict",
    "RecommendedOptionProjectedMetric",
    "RecommendedOptionProjectedMetricDict",
    "ResourceDetails",
    "ResourceDetailsDict",
    "ResourceNotFoundException",
    "ResourceNotFoundExceptionDict",
    "ResourceNotFoundExceptionError",
    "ResourceNotFoundExceptionErrorDict",
    "ResourceTagsCriteriaCondition",
    "ResourceTagsCriteriaConditionDict",
    "RollbackAutomationEventRequest",
    "RollbackAutomationEventRequestDict",
    "RollbackAutomationEventResponse",
    "RollbackAutomationEventResponseDict",
    "RulePreviewTotal",
    "RulePreviewTotalDict",
    "S3Destination",
    "S3DestinationConfig",
    "S3DestinationConfigDict",
    "S3DestinationDict",
    "SavingsOpportunity",
    "SavingsOpportunityDict",
    "Schedule",
    "ScheduleDict",
    "Scope",
    "ScopeDict",
    "ServiceConfiguration",
    "ServiceConfigurationDict",
    "ServiceQuotaExceededException",
    "ServiceQuotaExceededExceptionDict",
    "ServiceQuotaExceededExceptionError",
    "ServiceQuotaExceededExceptionErrorDict",
    "ServiceUnavailableException",
    "ServiceUnavailableExceptionDict",
    "ServiceUnavailableExceptionError",
    "ServiceUnavailableExceptionErrorDict",
    "StartAutomationEventRequest",
    "StartAutomationEventRequestDict",
    "StartAutomationEventResponse",
    "StartAutomationEventResponseDict",
    "StringCriteriaCondition",
    "StringCriteriaConditionDict",
    "Summary",
    "SummaryDict",
    "SummaryDimension",
    "SummaryDimensionDict",
    "SummaryTotals",
    "SummaryTotalsDict",
    "TagModel",
    "TagModelDict",
    "TagResourceRequest",
    "TagResourceRequestDict",
    "ThrottlingException",
    "ThrottlingExceptionDict",
    "ThrottlingExceptionError",
    "ThrottlingExceptionErrorDict",
    "TimePeriod",
    "TimePeriodDict",
    "UntagResourceRequest",
    "UntagResourceRequestDict",
    "UpdateAutomationRuleRequest",
    "UpdateAutomationRuleRequestDict",
    "UpdateAutomationRuleResponse",
    "UpdateAutomationRuleResponseDict",
    "UpdateEnrollmentConfigurationRequest",
    "UpdateEnrollmentConfigurationRequestDict",
    "UpdateEnrollmentConfigurationResponse",
    "UpdateEnrollmentConfigurationResponseDict",
    "UpdateEnrollmentStatusRequest",
    "UpdateEnrollmentStatusRequestDict",
    "UpdateEnrollmentStatusResponse",
    "UpdateEnrollmentStatusResponseDict",
    "UtilizationMetric",
    "UtilizationMetricDict",
    "UtilizationPreference",
    "UtilizationPreferenceDict",
    "VolumeConfiguration",
    "VolumeConfigurationDict",
    "VolumeRecommendation",
    "VolumeRecommendationDict",
    "VolumeRecommendationOption",
    "VolumeRecommendationOptionDict",
]
