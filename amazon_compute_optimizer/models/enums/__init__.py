from .allocation_strategy import AllocationStrategy, AllocationStrategyOrStr
from .auto_scaling_configuration import AutoScalingConfiguration, AutoScalingConfigurationOrStr
from .comparison import Comparison, ComparisonOrStr
from .cpu_vendor_architecture import CpuVendorArchitecture, CpuVendorArchitectureOrStr
from .currency import Currency, CurrencyOrStr
from .current_instance_performance_risk import CurrentInstancePerformanceRisk, CurrentInstancePerformanceRiskOrStr
from .current_performance_risk import CurrentPerformanceRisk, CurrentPerformanceRiskOrStr
from .current_performance_risk_ecs_service_recommendation import (
    CurrentPerformanceRiskEcsServiceRecommendation,
    CurrentPerformanceRiskEcsServiceRecommendationOrStr,
)
from .current_performance_risk_instance_recommendation import (
    CurrentPerformanceRiskInstanceRecommendation,
    CurrentPerformanceRiskInstanceRecommendationOrStr,
)
from .current_performance_risk_lambda_function_recommendation import (
    CurrentPerformanceRiskLambdaFunctionRecommendation,
    CurrentPerformanceRiskLambdaFunctionRecommendationOrStr,
)
from .current_performance_risk_volume_recommendation import (
    CurrentPerformanceRiskVolumeRecommendation,
    CurrentPerformanceRiskVolumeRecommendationOrStr,
)
from .current_storage_estimated_monthly_volume_io_ps_cost_variation import (
    CurrentStorageEstimatedMonthlyVolumeIoPsCostVariation,
    CurrentStorageEstimatedMonthlyVolumeIoPsCostVariationOrStr,
)
from .dimension import Dimension, DimensionOrStr
from .enhanced_infrastructure_metrics import EnhancedInfrastructureMetrics, EnhancedInfrastructureMetricsOrStr
from .enhanced_infrastructure_metrics_get_effective_recommendation_preferences_response import (
    EnhancedInfrastructureMetricsGetEffectiveRecommendationPreferencesResponse,
    EnhancedInfrastructureMetricsGetEffectiveRecommendationPreferencesResponseOrStr,
)
from .enhanced_infrastructure_metrics_put_recommendation_preferences_request import (
    EnhancedInfrastructureMetricsPutRecommendationPreferencesRequest,
    EnhancedInfrastructureMetricsPutRecommendationPreferencesRequestOrStr,
)
from .enhanced_infrastructure_metrics_recommendation_preferences_detail import (
    EnhancedInfrastructureMetricsRecommendationPreferencesDetail,
    EnhancedInfrastructureMetricsRecommendationPreferencesDetailOrStr,
)
from .estimated_monthly_volume_io_ps_cost_variation import (
    EstimatedMonthlyVolumeIoPsCostVariation,
    EstimatedMonthlyVolumeIoPsCostVariationOrStr,
)
from .event_status import EventStatus, EventStatusOrStr
from .event_status_aws_compute_optimizer_operations_api import (
    EventStatusAwsComputeOptimizerOperationsApi,
    EventStatusAwsComputeOptimizerOperationsApiOrStr,
)
from .event_type import EventType, EventTypeOrStr
from .fields_to_export import FieldsToExport, FieldsToExportOrStr
from .fields_to_export_aws_compute_optimizer_operations_api import (
    FieldsToExportAwsComputeOptimizerOperationsApi,
    FieldsToExportAwsComputeOptimizerOperationsApiOrStr,
)
from .fields_to_export_export_ebs_volume_recommendations_request import (
    FieldsToExportExportEbsVolumeRecommendationsRequest,
    FieldsToExportExportEbsVolumeRecommendationsRequestOrStr,
)
from .fields_to_export_export_ec2_instance_recommendations_request import (
    FieldsToExportExportEc2InstanceRecommendationsRequest,
    FieldsToExportExportEc2InstanceRecommendationsRequestOrStr,
)
from .fields_to_export_export_ecs_service_recommendations_request import (
    FieldsToExportExportEcsServiceRecommendationsRequest,
    FieldsToExportExportEcsServiceRecommendationsRequestOrStr,
)
from .fields_to_export_export_lambda_function_recommendations_request import (
    FieldsToExportExportLambdaFunctionRecommendationsRequest,
    FieldsToExportExportLambdaFunctionRecommendationsRequestOrStr,
)
from .fields_to_export_export_license_recommendations_request import (
    FieldsToExportExportLicenseRecommendationsRequest,
    FieldsToExportExportLicenseRecommendationsRequestOrStr,
)
from .fields_to_export_export_rds_database_recommendations_request import (
    FieldsToExportExportRdsDatabaseRecommendationsRequest,
    FieldsToExportExportRdsDatabaseRecommendationsRequestOrStr,
)
from .file_format import FileFormat, FileFormatOrStr
from .file_format_export_ecs_service_recommendations_request import (
    FileFormatExportEcsServiceRecommendationsRequest,
    FileFormatExportEcsServiceRecommendationsRequestOrStr,
)
from .file_format_export_license_recommendations_request import (
    FileFormatExportLicenseRecommendationsRequest,
    FileFormatExportLicenseRecommendationsRequestOrStr,
)
from .finding import Finding, FindingOrStr
from .finding_aws_compute_optimizer_operations_api import (
    FindingAwsComputeOptimizerOperationsApi,
    FindingAwsComputeOptimizerOperationsApiOrStr,
)
from .finding_ecs_service_recommendation import FindingEcsServiceRecommendation, FindingEcsServiceRecommendationOrStr
from .finding_instance_recommendation import FindingInstanceRecommendation, FindingInstanceRecommendationOrStr
from .finding_lambda_function_recommendation import (
    FindingLambdaFunctionRecommendation,
    FindingLambdaFunctionRecommendationOrStr,
)
from .finding_license_recommendation import FindingLicenseRecommendation, FindingLicenseRecommendationOrStr
from .finding_reason_code import FindingReasonCode, FindingReasonCodeOrStr
from .finding_reason_code_aws_compute_optimizer_operations_api import (
    FindingReasonCodeAwsComputeOptimizerOperationsApi,
    FindingReasonCodeAwsComputeOptimizerOperationsApiOrStr,
)
from .finding_reason_code_instance_recommendation import (
    FindingReasonCodeInstanceRecommendation,
    FindingReasonCodeInstanceRecommendationOrStr,
)
from .finding_reason_code_lambda_function_recommendation import (
    FindingReasonCodeLambdaFunctionRecommendation,
    FindingReasonCodeLambdaFunctionRecommendationOrStr,
)
from .finding_volume_recommendation import FindingVolumeRecommendation, FindingVolumeRecommendationOrStr
from .headroom import Headroom, HeadroomOrStr
from .idle import Idle, IdleOrStr
from .idle_aws_compute_optimizer_operations_api import (
    IdleAwsComputeOptimizerOperationsApi,
    IdleAwsComputeOptimizerOperationsApiOrStr,
)
from .inferred_workload_types import InferredWorkloadTypes, InferredWorkloadTypesOrStr
from .inferred_workload_types_amazon_emr import InferredWorkloadTypesAmazonEmr, InferredWorkloadTypesAmazonEmrOrStr
from .inferred_workload_types_put_recommendation_preferences_request import (
    InferredWorkloadTypesPutRecommendationPreferencesRequest,
    InferredWorkloadTypesPutRecommendationPreferencesRequestOrStr,
)
from .inferred_workload_types_recommendation_preferences_detail import (
    InferredWorkloadTypesRecommendationPreferencesDetail,
    InferredWorkloadTypesRecommendationPreferencesDetailOrStr,
)
from .instance_finding import InstanceFinding, InstanceFindingOrStr
from .instance_finding_reason_code import InstanceFindingReasonCode, InstanceFindingReasonCodeOrStr
from .instance_state import InstanceState, InstanceStateOrStr
from .launch_type import LaunchType, LaunchTypeOrStr
from .license_edition import LicenseEdition, LicenseEditionOrStr
from .license_edition_license_recommendation_option import (
    LicenseEditionLicenseRecommendationOption,
    LicenseEditionLicenseRecommendationOptionOrStr,
)
from .license_model import LicenseModel, LicenseModelOrStr
from .license_model_license_recommendation_option import (
    LicenseModelLicenseRecommendationOption,
    LicenseModelLicenseRecommendationOptionOrStr,
)
from .license_name import LicenseName, LicenseNameOrStr
from .look_back_period import LookBackPeriod, LookBackPeriodOrStr
from .look_back_period_aws_compute_optimizer_operations_api import (
    LookBackPeriodAwsComputeOptimizerOperationsApi,
    LookBackPeriodAwsComputeOptimizerOperationsApiOrStr,
)
from .look_back_period_ebs_effective_recommendation_preferences import (
    LookBackPeriodEbsEffectiveRecommendationPreferences,
    LookBackPeriodEbsEffectiveRecommendationPreferencesOrStr,
)
from .look_back_period_ecs_effective_recommendation_preferences import (
    LookBackPeriodEcsEffectiveRecommendationPreferences,
    LookBackPeriodEcsEffectiveRecommendationPreferencesOrStr,
)
from .look_back_period_get_effective_recommendation_preferences_response import (
    LookBackPeriodGetEffectiveRecommendationPreferencesResponse,
    LookBackPeriodGetEffectiveRecommendationPreferencesResponseOrStr,
)
from .look_back_period_put_recommendation_preferences_request import (
    LookBackPeriodPutRecommendationPreferencesRequest,
    LookBackPeriodPutRecommendationPreferencesRequestOrStr,
)
from .look_back_period_recommendation_preferences_detail import (
    LookBackPeriodRecommendationPreferencesDetail,
    LookBackPeriodRecommendationPreferencesDetailOrStr,
)
from .metric_name import MetricName, MetricNameOrStr
from .migration_effort import MigrationEffort, MigrationEffortOrStr
from .name import Name, NameOrStr
from .name_aws_compute_optimizer_operations_api import (
    NameAwsComputeOptimizerOperationsApi,
    NameAwsComputeOptimizerOperationsApiOrStr,
)
from .name_ebs_filter import NameEbsFilter, NameEbsFilterOrStr
from .name_ebs_utilization_metric import NameEbsUtilizationMetric, NameEbsUtilizationMetricOrStr
from .name_ecs_service_projected_metric import NameEcsServiceProjectedMetric, NameEcsServiceProjectedMetricOrStr
from .name_ecs_service_projected_utilization_metric import (
    NameEcsServiceProjectedUtilizationMetric,
    NameEcsServiceProjectedUtilizationMetricOrStr,
)
from .name_ecs_service_recommendation_filter import (
    NameEcsServiceRecommendationFilter,
    NameEcsServiceRecommendationFilterOrStr,
)
from .name_ecs_service_utilization_metric import NameEcsServiceUtilizationMetric, NameEcsServiceUtilizationMetricOrStr
from .name_effective_preferred_resource import NameEffectivePreferredResource, NameEffectivePreferredResourceOrStr
from .name_enrollment_filter import NameEnrollmentFilter, NameEnrollmentFilterOrStr
from .name_filter import NameFilter, NameFilterOrStr
from .name_idle_summary import NameIdleSummary, NameIdleSummaryOrStr
from .name_idle_utilization_metric import NameIdleUtilizationMetric, NameIdleUtilizationMetricOrStr
from .name_job_filter import NameJobFilter, NameJobFilterOrStr
from .name_lambda_function_memory_projected_metric import (
    NameLambdaFunctionMemoryProjectedMetric,
    NameLambdaFunctionMemoryProjectedMetricOrStr,
)
from .name_lambda_function_recommendation_filter import (
    NameLambdaFunctionRecommendationFilter,
    NameLambdaFunctionRecommendationFilterOrStr,
)
from .name_lambda_function_utilization_metric import (
    NameLambdaFunctionUtilizationMetric,
    NameLambdaFunctionUtilizationMetricOrStr,
)
from .name_license_recommendation_filter import NameLicenseRecommendationFilter, NameLicenseRecommendationFilterOrStr
from .name_preferred_resource import NamePreferredResource, NamePreferredResourceOrStr
from .name_projected_metric import NameProjectedMetric, NameProjectedMetricOrStr
from .name_rds_database_projected_metric import NameRdsDatabaseProjectedMetric, NameRdsDatabaseProjectedMetricOrStr
from .name_rdsdb_recommendation_filter import NameRdsdbRecommendationFilter, NameRdsdbRecommendationFilterOrStr
from .name_rdsdb_utilization_metric import NameRdsdbUtilizationMetric, NameRdsdbUtilizationMetricOrStr
from .name_reason_code_summary import NameReasonCodeSummary, NameReasonCodeSummaryOrStr
from .name_scope import NameScope, NameScopeOrStr
from .name_summary import NameSummary, NameSummaryOrStr
from .order import Order, OrderOrStr
from .organization_rule_mode import OrganizationRuleMode, OrganizationRuleModeOrStr
from .platform_difference import PlatformDifference, PlatformDifferenceOrStr
from .provider import Provider, ProviderOrStr
from .recommendation_preference_name import RecommendationPreferenceName, RecommendationPreferenceNameOrStr
from .recommendation_resource_type import RecommendationResourceType, RecommendationResourceTypeOrStr
from .recommendation_source_type import RecommendationSourceType, RecommendationSourceTypeOrStr
from .recommended_action_type import RecommendedActionType, RecommendedActionTypeOrStr
from .recommended_action_type_preview_result import (
    RecommendedActionTypePreviewResult,
    RecommendedActionTypePreviewResultOrStr,
)
from .recommended_action_type_recommended_action import (
    RecommendedActionTypeRecommendedAction,
    RecommendedActionTypeRecommendedActionOrStr,
)
from .resource_type import ResourceType, ResourceTypeOrStr
from .resource_type_aws_compute_optimizer_aws_compute_optimizer_api import (
    ResourceTypeAwsComputeOptimizerAwsComputeOptimizerApi,
    ResourceTypeAwsComputeOptimizerAwsComputeOptimizerApiOrStr,
)
from .resource_type_aws_compute_optimizer_operations_api import (
    ResourceTypeAwsComputeOptimizerOperationsApi,
    ResourceTypeAwsComputeOptimizerOperationsApiOrStr,
)
from .resource_type_get_recommendation_preferences_request import (
    ResourceTypeGetRecommendationPreferencesRequest,
    ResourceTypeGetRecommendationPreferencesRequestOrStr,
)
from .resource_type_idle_recommendation_error import (
    ResourceTypeIdleRecommendationError,
    ResourceTypeIdleRecommendationErrorOrStr,
)
from .resource_type_recommendation_export_job import (
    ResourceTypeRecommendationExportJob,
    ResourceTypeRecommendationExportJobOrStr,
)
from .resource_type_variant_swisbd import ResourceTypeVariantSwisbd, ResourceTypeVariantSwisbdOrStr
from .resource_type_without_ec2_instance import ResourceTypeWithoutEc2Instance, ResourceTypeWithoutEc2InstanceOrStr
from .rule_apply_order import RuleApplyOrder, RuleApplyOrderOrStr
from .rule_type import RuleType, RuleTypeOrStr
from .rule_type_create_automation_rule_request import (
    RuleTypeCreateAutomationRuleRequest,
    RuleTypeCreateAutomationRuleRequestOrStr,
)
from .rule_type_create_automation_rule_response import (
    RuleTypeCreateAutomationRuleResponse,
    RuleTypeCreateAutomationRuleResponseOrStr,
)
from .rule_type_get_automation_rule_response import (
    RuleTypeGetAutomationRuleResponse,
    RuleTypeGetAutomationRuleResponseOrStr,
)
from .rule_type_list_automation_rule_preview_summaries_request import (
    RuleTypeListAutomationRulePreviewSummariesRequest,
    RuleTypeListAutomationRulePreviewSummariesRequestOrStr,
)
from .rule_type_update_automation_rule_request import (
    RuleTypeUpdateAutomationRuleRequest,
    RuleTypeUpdateAutomationRuleRequestOrStr,
)
from .rule_type_update_automation_rule_response import (
    RuleTypeUpdateAutomationRuleResponse,
    RuleTypeUpdateAutomationRuleResponseOrStr,
)
from .savings_estimation_mode import SavingsEstimationMode, SavingsEstimationModeOrStr
from .savings_estimation_mode_aws_compute_optimizer_aws_compute_optimizer_api import (
    SavingsEstimationModeAwsComputeOptimizerAwsComputeOptimizerApi,
    SavingsEstimationModeAwsComputeOptimizerAwsComputeOptimizerApiOrStr,
)
from .savings_estimation_mode_put_recommendation_preferences_request import (
    SavingsEstimationModePutRecommendationPreferencesRequest,
    SavingsEstimationModePutRecommendationPreferencesRequestOrStr,
)
from .source import Source, SourceOrStr
from .source_aws_compute_optimizer_operations_api import (
    SourceAwsComputeOptimizerOperationsApi,
    SourceAwsComputeOptimizerOperationsApiOrStr,
)
from .source_ebs_savings_estimation_mode import SourceEbsSavingsEstimationMode, SourceEbsSavingsEstimationModeOrStr
from .source_ecs_savings_estimation_mode import SourceEcsSavingsEstimationMode, SourceEcsSavingsEstimationModeOrStr
from .source_instance_savings_estimation_mode import (
    SourceInstanceSavingsEstimationMode,
    SourceInstanceSavingsEstimationModeOrStr,
)
from .source_lambda_savings_estimation_mode import (
    SourceLambdaSavingsEstimationMode,
    SourceLambdaSavingsEstimationModeOrStr,
)
from .stat import Stat, StatOrStr
from .statistic import Statistic, StatisticOrStr
from .statistic_ecs_service_projected_utilization_metric import (
    StatisticEcsServiceProjectedUtilizationMetric,
    StatisticEcsServiceProjectedUtilizationMetricOrStr,
)
from .statistic_lambda_function_memory_projected_metric import (
    StatisticLambdaFunctionMemoryProjectedMetric,
    StatisticLambdaFunctionMemoryProjectedMetricOrStr,
)
from .statistic_rdsdb_utilization_metric import StatisticRdsdbUtilizationMetric, StatisticRdsdbUtilizationMetricOrStr
from .status import Status, StatusOrStr
from .status_aws_compute_optimizer_automation_rule_api import (
    StatusAwsComputeOptimizerAutomationRuleApi,
    StatusAwsComputeOptimizerAutomationRuleApiOrStr,
)
from .status_aws_compute_optimizer_aws_compute_optimizer_api import (
    StatusAwsComputeOptimizerAwsComputeOptimizerApi,
    StatusAwsComputeOptimizerAwsComputeOptimizerApiOrStr,
)
from .status_aws_compute_optimizer_operations_api import (
    StatusAwsComputeOptimizerOperationsApi,
    StatusAwsComputeOptimizerOperationsApiOrStr,
)
from .status_code import StatusCode, StatusCodeOrStr
from .status_create_automation_rule_request import (
    StatusCreateAutomationRuleRequest,
    StatusCreateAutomationRuleRequestOrStr,
)
from .status_create_automation_rule_response import (
    StatusCreateAutomationRuleResponse,
    StatusCreateAutomationRuleResponseOrStr,
)
from .status_recommendation_export_job import StatusRecommendationExportJob, StatusRecommendationExportJobOrStr
from .status_update_automation_rule_request import (
    StatusUpdateAutomationRuleRequest,
    StatusUpdateAutomationRuleRequestOrStr,
)
from .status_update_automation_rule_response import (
    StatusUpdateAutomationRuleResponse,
    StatusUpdateAutomationRuleResponseOrStr,
)
from .status_update_enrollment_configuration_request import (
    StatusUpdateEnrollmentConfigurationRequest,
    StatusUpdateEnrollmentConfigurationRequestOrStr,
)
from .status_update_enrollment_configuration_response import (
    StatusUpdateEnrollmentConfigurationResponse,
    StatusUpdateEnrollmentConfigurationResponseOrStr,
)
from .status_update_enrollment_status_request import (
    StatusUpdateEnrollmentStatusRequest,
    StatusUpdateEnrollmentStatusRequestOrStr,
)
from .status_variant_nqedln import StatusVariantNqedln, StatusVariantNqedlnOrStr
from .step_status import StepStatus, StepStatusOrStr
from .step_type import StepType, StepTypeOrStr
from .storage_finding import StorageFinding, StorageFindingOrStr
from .storage_finding_reason_code import StorageFindingReasonCode, StorageFindingReasonCodeOrStr
from .threshold import Threshold, ThresholdOrStr
from .type import Type, TypeOrStr
from .x_amz_target import XAmzTarget, XAmzTargetOrStr
from .x_amz_target_aws_compute_optimizer_automation_event_api import (
    XAmzTargetAwsComputeOptimizerAutomationEventApi,
    XAmzTargetAwsComputeOptimizerAutomationEventApiOrStr,
)
from .x_amz_target_aws_compute_optimizer_automation_rule_api import (
    XAmzTargetAwsComputeOptimizerAutomationRuleApi,
    XAmzTargetAwsComputeOptimizerAutomationRuleApiOrStr,
)
from .x_amz_target_aws_compute_optimizer_aws_compute_optimizer_api import (
    XAmzTargetAwsComputeOptimizerAwsComputeOptimizerApi,
    XAmzTargetAwsComputeOptimizerAwsComputeOptimizerApiOrStr,
)
from .x_amz_target_aws_compute_optimizer_operations_api import (
    XAmzTargetAwsComputeOptimizerOperationsApi,
    XAmzTargetAwsComputeOptimizerOperationsApiOrStr,
)
from .x_amz_target_delete_automation_rule import XAmzTargetDeleteAutomationRule, XAmzTargetDeleteAutomationRuleOrStr
from .x_amz_target_describe_recommendation_export_jobs import (
    XAmzTargetDescribeRecommendationExportJobs,
    XAmzTargetDescribeRecommendationExportJobsOrStr,
)
from .x_amz_target_disassociate_accounts import XAmzTargetDisassociateAccounts, XAmzTargetDisassociateAccountsOrStr
from .x_amz_target_export_auto_scaling_group_recommendations import (
    XAmzTargetExportAutoScalingGroupRecommendations,
    XAmzTargetExportAutoScalingGroupRecommendationsOrStr,
)
from .x_amz_target_export_ebs_volume_recommendations import (
    XAmzTargetExportEbsVolumeRecommendations,
    XAmzTargetExportEbsVolumeRecommendationsOrStr,
)
from .x_amz_target_export_ec2_instance_recommendations import (
    XAmzTargetExportEc2InstanceRecommendations,
    XAmzTargetExportEc2InstanceRecommendationsOrStr,
)
from .x_amz_target_export_ecs_service_recommendations import (
    XAmzTargetExportEcsServiceRecommendations,
    XAmzTargetExportEcsServiceRecommendationsOrStr,
)
from .x_amz_target_export_idle_recommendations import (
    XAmzTargetExportIdleRecommendations,
    XAmzTargetExportIdleRecommendationsOrStr,
)
from .x_amz_target_export_lambda_function_recommendations import (
    XAmzTargetExportLambdaFunctionRecommendations,
    XAmzTargetExportLambdaFunctionRecommendationsOrStr,
)
from .x_amz_target_export_license_recommendations import (
    XAmzTargetExportLicenseRecommendations,
    XAmzTargetExportLicenseRecommendationsOrStr,
)
from .x_amz_target_export_rds_database_recommendations import (
    XAmzTargetExportRdsDatabaseRecommendations,
    XAmzTargetExportRdsDatabaseRecommendationsOrStr,
)
from .x_amz_target_get_auto_scaling_group_recommendations import (
    XAmzTargetGetAutoScalingGroupRecommendations,
    XAmzTargetGetAutoScalingGroupRecommendationsOrStr,
)
from .x_amz_target_get_automation_rule import XAmzTargetGetAutomationRule, XAmzTargetGetAutomationRuleOrStr
from .x_amz_target_get_ebs_volume_recommendations import (
    XAmzTargetGetEbsVolumeRecommendations,
    XAmzTargetGetEbsVolumeRecommendationsOrStr,
)
from .x_amz_target_get_ec2_instance_recommendations import (
    XAmzTargetGetEc2InstanceRecommendations,
    XAmzTargetGetEc2InstanceRecommendationsOrStr,
)
from .x_amz_target_get_ec2_recommendation_projected_metrics import (
    XAmzTargetGetEc2RecommendationProjectedMetrics,
    XAmzTargetGetEc2RecommendationProjectedMetricsOrStr,
)
from .x_amz_target_get_ecs_service_recommendation_projected_metrics import (
    XAmzTargetGetEcsServiceRecommendationProjectedMetrics,
    XAmzTargetGetEcsServiceRecommendationProjectedMetricsOrStr,
)
from .x_amz_target_get_ecs_service_recommendations import (
    XAmzTargetGetEcsServiceRecommendations,
    XAmzTargetGetEcsServiceRecommendationsOrStr,
)
from .x_amz_target_get_effective_recommendation_preferences import (
    XAmzTargetGetEffectiveRecommendationPreferences,
    XAmzTargetGetEffectiveRecommendationPreferencesOrStr,
)
from .x_amz_target_get_enrollment_configuration import (
    XAmzTargetGetEnrollmentConfiguration,
    XAmzTargetGetEnrollmentConfigurationOrStr,
)
from .x_amz_target_get_enrollment_status import XAmzTargetGetEnrollmentStatus, XAmzTargetGetEnrollmentStatusOrStr
from .x_amz_target_get_enrollment_statuses_for_organization import (
    XAmzTargetGetEnrollmentStatusesForOrganization,
    XAmzTargetGetEnrollmentStatusesForOrganizationOrStr,
)
from .x_amz_target_get_idle_recommendations import (
    XAmzTargetGetIdleRecommendations,
    XAmzTargetGetIdleRecommendationsOrStr,
)
from .x_amz_target_get_lambda_function_recommendations import (
    XAmzTargetGetLambdaFunctionRecommendations,
    XAmzTargetGetLambdaFunctionRecommendationsOrStr,
)
from .x_amz_target_get_license_recommendations import (
    XAmzTargetGetLicenseRecommendations,
    XAmzTargetGetLicenseRecommendationsOrStr,
)
from .x_amz_target_get_rds_database_recommendation_projected_metrics import (
    XAmzTargetGetRdsDatabaseRecommendationProjectedMetrics,
    XAmzTargetGetRdsDatabaseRecommendationProjectedMetricsOrStr,
)
from .x_amz_target_get_rds_database_recommendations import (
    XAmzTargetGetRdsDatabaseRecommendations,
    XAmzTargetGetRdsDatabaseRecommendationsOrStr,
)
from .x_amz_target_get_recommendation_preferences import (
    XAmzTargetGetRecommendationPreferences,
    XAmzTargetGetRecommendationPreferencesOrStr,
)
from .x_amz_target_get_recommendation_summaries import (
    XAmzTargetGetRecommendationSummaries,
    XAmzTargetGetRecommendationSummariesOrStr,
)
from .x_amz_target_list_accounts import XAmzTargetListAccounts, XAmzTargetListAccountsOrStr
from .x_amz_target_list_automation_event_steps import (
    XAmzTargetListAutomationEventSteps,
    XAmzTargetListAutomationEventStepsOrStr,
)
from .x_amz_target_list_automation_event_summaries import (
    XAmzTargetListAutomationEventSummaries,
    XAmzTargetListAutomationEventSummariesOrStr,
)
from .x_amz_target_list_automation_events import XAmzTargetListAutomationEvents, XAmzTargetListAutomationEventsOrStr
from .x_amz_target_list_automation_rule_preview import (
    XAmzTargetListAutomationRulePreview,
    XAmzTargetListAutomationRulePreviewOrStr,
)
from .x_amz_target_list_automation_rule_preview_summaries import (
    XAmzTargetListAutomationRulePreviewSummaries,
    XAmzTargetListAutomationRulePreviewSummariesOrStr,
)
from .x_amz_target_list_automation_rules import XAmzTargetListAutomationRules, XAmzTargetListAutomationRulesOrStr
from .x_amz_target_list_recommended_action_summaries import (
    XAmzTargetListRecommendedActionSummaries,
    XAmzTargetListRecommendedActionSummariesOrStr,
)
from .x_amz_target_list_recommended_actions import (
    XAmzTargetListRecommendedActions,
    XAmzTargetListRecommendedActionsOrStr,
)
from .x_amz_target_list_tags_for_resource import XAmzTargetListTagsForResource, XAmzTargetListTagsForResourceOrStr
from .x_amz_target_put_recommendation_preferences import (
    XAmzTargetPutRecommendationPreferences,
    XAmzTargetPutRecommendationPreferencesOrStr,
)
from .x_amz_target_start_automation_event import XAmzTargetStartAutomationEvent, XAmzTargetStartAutomationEventOrStr
from .x_amz_target_tag_resource import XAmzTargetTagResource, XAmzTargetTagResourceOrStr
from .x_amz_target_untag_resource import XAmzTargetUntagResource, XAmzTargetUntagResourceOrStr
from .x_amz_target_update_automation_rule import XAmzTargetUpdateAutomationRule, XAmzTargetUpdateAutomationRuleOrStr
from .x_amz_target_update_enrollment_configuration import (
    XAmzTargetUpdateEnrollmentConfiguration,
    XAmzTargetUpdateEnrollmentConfigurationOrStr,
)
from .x_amz_target_update_enrollment_status import (
    XAmzTargetUpdateEnrollmentStatus,
    XAmzTargetUpdateEnrollmentStatusOrStr,
)

__all__ = [
    "AllocationStrategy",
    "AllocationStrategyOrStr",
    "AutoScalingConfiguration",
    "AutoScalingConfigurationOrStr",
    "Comparison",
    "ComparisonOrStr",
    "CpuVendorArchitecture",
    "CpuVendorArchitectureOrStr",
    "Currency",
    "CurrencyOrStr",
    "CurrentInstancePerformanceRisk",
    "CurrentInstancePerformanceRiskOrStr",
    "CurrentPerformanceRisk",
    "CurrentPerformanceRiskEcsServiceRecommendation",
    "CurrentPerformanceRiskEcsServiceRecommendationOrStr",
    "CurrentPerformanceRiskInstanceRecommendation",
    "CurrentPerformanceRiskInstanceRecommendationOrStr",
    "CurrentPerformanceRiskLambdaFunctionRecommendation",
    "CurrentPerformanceRiskLambdaFunctionRecommendationOrStr",
    "CurrentPerformanceRiskOrStr",
    "CurrentPerformanceRiskVolumeRecommendation",
    "CurrentPerformanceRiskVolumeRecommendationOrStr",
    "CurrentStorageEstimatedMonthlyVolumeIoPsCostVariation",
    "CurrentStorageEstimatedMonthlyVolumeIoPsCostVariationOrStr",
    "Dimension",
    "DimensionOrStr",
    "EnhancedInfrastructureMetrics",
    "EnhancedInfrastructureMetricsGetEffectiveRecommendationPreferencesResponse",
    "EnhancedInfrastructureMetricsGetEffectiveRecommendationPreferencesResponseOrStr",
    "EnhancedInfrastructureMetricsOrStr",
    "EnhancedInfrastructureMetricsPutRecommendationPreferencesRequest",
    "EnhancedInfrastructureMetricsPutRecommendationPreferencesRequestOrStr",
    "EnhancedInfrastructureMetricsRecommendationPreferencesDetail",
    "EnhancedInfrastructureMetricsRecommendationPreferencesDetailOrStr",
    "EstimatedMonthlyVolumeIoPsCostVariation",
    "EstimatedMonthlyVolumeIoPsCostVariationOrStr",
    "EventStatus",
    "EventStatusAwsComputeOptimizerOperationsApi",
    "EventStatusAwsComputeOptimizerOperationsApiOrStr",
    "EventStatusOrStr",
    "EventType",
    "EventTypeOrStr",
    "FieldsToExport",
    "FieldsToExportAwsComputeOptimizerOperationsApi",
    "FieldsToExportAwsComputeOptimizerOperationsApiOrStr",
    "FieldsToExportExportEbsVolumeRecommendationsRequest",
    "FieldsToExportExportEbsVolumeRecommendationsRequestOrStr",
    "FieldsToExportExportEc2InstanceRecommendationsRequest",
    "FieldsToExportExportEc2InstanceRecommendationsRequestOrStr",
    "FieldsToExportExportEcsServiceRecommendationsRequest",
    "FieldsToExportExportEcsServiceRecommendationsRequestOrStr",
    "FieldsToExportExportLambdaFunctionRecommendationsRequest",
    "FieldsToExportExportLambdaFunctionRecommendationsRequestOrStr",
    "FieldsToExportExportLicenseRecommendationsRequest",
    "FieldsToExportExportLicenseRecommendationsRequestOrStr",
    "FieldsToExportExportRdsDatabaseRecommendationsRequest",
    "FieldsToExportExportRdsDatabaseRecommendationsRequestOrStr",
    "FieldsToExportOrStr",
    "FileFormat",
    "FileFormatExportEcsServiceRecommendationsRequest",
    "FileFormatExportEcsServiceRecommendationsRequestOrStr",
    "FileFormatExportLicenseRecommendationsRequest",
    "FileFormatExportLicenseRecommendationsRequestOrStr",
    "FileFormatOrStr",
    "Finding",
    "FindingAwsComputeOptimizerOperationsApi",
    "FindingAwsComputeOptimizerOperationsApiOrStr",
    "FindingEcsServiceRecommendation",
    "FindingEcsServiceRecommendationOrStr",
    "FindingInstanceRecommendation",
    "FindingInstanceRecommendationOrStr",
    "FindingLambdaFunctionRecommendation",
    "FindingLambdaFunctionRecommendationOrStr",
    "FindingLicenseRecommendation",
    "FindingLicenseRecommendationOrStr",
    "FindingOrStr",
    "FindingReasonCode",
    "FindingReasonCodeAwsComputeOptimizerOperationsApi",
    "FindingReasonCodeAwsComputeOptimizerOperationsApiOrStr",
    "FindingReasonCodeInstanceRecommendation",
    "FindingReasonCodeInstanceRecommendationOrStr",
    "FindingReasonCodeLambdaFunctionRecommendation",
    "FindingReasonCodeLambdaFunctionRecommendationOrStr",
    "FindingReasonCodeOrStr",
    "FindingVolumeRecommendation",
    "FindingVolumeRecommendationOrStr",
    "Headroom",
    "HeadroomOrStr",
    "Idle",
    "IdleAwsComputeOptimizerOperationsApi",
    "IdleAwsComputeOptimizerOperationsApiOrStr",
    "IdleOrStr",
    "InferredWorkloadTypes",
    "InferredWorkloadTypesAmazonEmr",
    "InferredWorkloadTypesAmazonEmrOrStr",
    "InferredWorkloadTypesOrStr",
    "InferredWorkloadTypesPutRecommendationPreferencesRequest",
    "InferredWorkloadTypesPutRecommendationPreferencesRequestOrStr",
    "InferredWorkloadTypesRecommendationPreferencesDetail",
    "InferredWorkloadTypesRecommendationPreferencesDetailOrStr",
    "InstanceFinding",
    "InstanceFindingOrStr",
    "InstanceFindingReasonCode",
    "InstanceFindingReasonCodeOrStr",
    "InstanceState",
    "InstanceStateOrStr",
    "LaunchType",
    "LaunchTypeOrStr",
    "LicenseEdition",
    "LicenseEditionLicenseRecommendationOption",
    "LicenseEditionLicenseRecommendationOptionOrStr",
    "LicenseEditionOrStr",
    "LicenseModel",
    "LicenseModelLicenseRecommendationOption",
    "LicenseModelLicenseRecommendationOptionOrStr",
    "LicenseModelOrStr",
    "LicenseName",
    "LicenseNameOrStr",
    "LookBackPeriod",
    "LookBackPeriodAwsComputeOptimizerOperationsApi",
    "LookBackPeriodAwsComputeOptimizerOperationsApiOrStr",
    "LookBackPeriodEbsEffectiveRecommendationPreferences",
    "LookBackPeriodEbsEffectiveRecommendationPreferencesOrStr",
    "LookBackPeriodEcsEffectiveRecommendationPreferences",
    "LookBackPeriodEcsEffectiveRecommendationPreferencesOrStr",
    "LookBackPeriodGetEffectiveRecommendationPreferencesResponse",
    "LookBackPeriodGetEffectiveRecommendationPreferencesResponseOrStr",
    "LookBackPeriodOrStr",
    "LookBackPeriodPutRecommendationPreferencesRequest",
    "LookBackPeriodPutRecommendationPreferencesRequestOrStr",
    "LookBackPeriodRecommendationPreferencesDetail",
    "LookBackPeriodRecommendationPreferencesDetailOrStr",
    "MetricName",
    "MetricNameOrStr",
    "MigrationEffort",
    "MigrationEffortOrStr",
    "Name",
    "NameAwsComputeOptimizerOperationsApi",
    "NameAwsComputeOptimizerOperationsApiOrStr",
    "NameEbsFilter",
    "NameEbsFilterOrStr",
    "NameEbsUtilizationMetric",
    "NameEbsUtilizationMetricOrStr",
    "NameEcsServiceProjectedMetric",
    "NameEcsServiceProjectedMetricOrStr",
    "NameEcsServiceProjectedUtilizationMetric",
    "NameEcsServiceProjectedUtilizationMetricOrStr",
    "NameEcsServiceRecommendationFilter",
    "NameEcsServiceRecommendationFilterOrStr",
    "NameEcsServiceUtilizationMetric",
    "NameEcsServiceUtilizationMetricOrStr",
    "NameEffectivePreferredResource",
    "NameEffectivePreferredResourceOrStr",
    "NameEnrollmentFilter",
    "NameEnrollmentFilterOrStr",
    "NameFilter",
    "NameFilterOrStr",
    "NameIdleSummary",
    "NameIdleSummaryOrStr",
    "NameIdleUtilizationMetric",
    "NameIdleUtilizationMetricOrStr",
    "NameJobFilter",
    "NameJobFilterOrStr",
    "NameLambdaFunctionMemoryProjectedMetric",
    "NameLambdaFunctionMemoryProjectedMetricOrStr",
    "NameLambdaFunctionRecommendationFilter",
    "NameLambdaFunctionRecommendationFilterOrStr",
    "NameLambdaFunctionUtilizationMetric",
    "NameLambdaFunctionUtilizationMetricOrStr",
    "NameLicenseRecommendationFilter",
    "NameLicenseRecommendationFilterOrStr",
    "NameOrStr",
    "NamePreferredResource",
    "NamePreferredResourceOrStr",
    "NameProjectedMetric",
    "NameProjectedMetricOrStr",
    "NameRdsDatabaseProjectedMetric",
    "NameRdsDatabaseProjectedMetricOrStr",
    "NameRdsdbRecommendationFilter",
    "NameRdsdbRecommendationFilterOrStr",
    "NameRdsdbUtilizationMetric",
    "NameRdsdbUtilizationMetricOrStr",
    "NameReasonCodeSummary",
    "NameReasonCodeSummaryOrStr",
    "NameScope",
    "NameScopeOrStr",
    "NameSummary",
    "NameSummaryOrStr",
    "Order",
    "OrderOrStr",
    "OrganizationRuleMode",
    "OrganizationRuleModeOrStr",
    "PlatformDifference",
    "PlatformDifferenceOrStr",
    "Provider",
    "ProviderOrStr",
    "RecommendationPreferenceName",
    "RecommendationPreferenceNameOrStr",
    "RecommendationResourceType",
    "RecommendationResourceTypeOrStr",
    "RecommendationSourceType",
    "RecommendationSourceTypeOrStr",
    "RecommendedActionType",
    "RecommendedActionTypeOrStr",
    "RecommendedActionTypePreviewResult",
    "RecommendedActionTypePreviewResultOrStr",
    "RecommendedActionTypeRecommendedAction",
    "RecommendedActionTypeRecommendedActionOrStr",
    "ResourceType",
    "ResourceTypeAwsComputeOptimizerAwsComputeOptimizerApi",
    "ResourceTypeAwsComputeOptimizerAwsComputeOptimizerApiOrStr",
    "ResourceTypeAwsComputeOptimizerOperationsApi",
    "ResourceTypeAwsComputeOptimizerOperationsApiOrStr",
    "ResourceTypeGetRecommendationPreferencesRequest",
    "ResourceTypeGetRecommendationPreferencesRequestOrStr",
    "ResourceTypeIdleRecommendationError",
    "ResourceTypeIdleRecommendationErrorOrStr",
    "ResourceTypeOrStr",
    "ResourceTypeRecommendationExportJob",
    "ResourceTypeRecommendationExportJobOrStr",
    "ResourceTypeVariantSwisbd",
    "ResourceTypeVariantSwisbdOrStr",
    "ResourceTypeWithoutEc2Instance",
    "ResourceTypeWithoutEc2InstanceOrStr",
    "RuleApplyOrder",
    "RuleApplyOrderOrStr",
    "RuleType",
    "RuleTypeCreateAutomationRuleRequest",
    "RuleTypeCreateAutomationRuleRequestOrStr",
    "RuleTypeCreateAutomationRuleResponse",
    "RuleTypeCreateAutomationRuleResponseOrStr",
    "RuleTypeGetAutomationRuleResponse",
    "RuleTypeGetAutomationRuleResponseOrStr",
    "RuleTypeListAutomationRulePreviewSummariesRequest",
    "RuleTypeListAutomationRulePreviewSummariesRequestOrStr",
    "RuleTypeOrStr",
    "RuleTypeUpdateAutomationRuleRequest",
    "RuleTypeUpdateAutomationRuleRequestOrStr",
    "RuleTypeUpdateAutomationRuleResponse",
    "RuleTypeUpdateAutomationRuleResponseOrStr",
    "SavingsEstimationMode",
    "SavingsEstimationModeAwsComputeOptimizerAwsComputeOptimizerApi",
    "SavingsEstimationModeAwsComputeOptimizerAwsComputeOptimizerApiOrStr",
    "SavingsEstimationModeOrStr",
    "SavingsEstimationModePutRecommendationPreferencesRequest",
    "SavingsEstimationModePutRecommendationPreferencesRequestOrStr",
    "Source",
    "SourceAwsComputeOptimizerOperationsApi",
    "SourceAwsComputeOptimizerOperationsApiOrStr",
    "SourceEbsSavingsEstimationMode",
    "SourceEbsSavingsEstimationModeOrStr",
    "SourceEcsSavingsEstimationMode",
    "SourceEcsSavingsEstimationModeOrStr",
    "SourceInstanceSavingsEstimationMode",
    "SourceInstanceSavingsEstimationModeOrStr",
    "SourceLambdaSavingsEstimationMode",
    "SourceLambdaSavingsEstimationModeOrStr",
    "SourceOrStr",
    "Stat",
    "StatOrStr",
    "Statistic",
    "StatisticEcsServiceProjectedUtilizationMetric",
    "StatisticEcsServiceProjectedUtilizationMetricOrStr",
    "StatisticLambdaFunctionMemoryProjectedMetric",
    "StatisticLambdaFunctionMemoryProjectedMetricOrStr",
    "StatisticOrStr",
    "StatisticRdsdbUtilizationMetric",
    "StatisticRdsdbUtilizationMetricOrStr",
    "Status",
    "StatusAwsComputeOptimizerAutomationRuleApi",
    "StatusAwsComputeOptimizerAutomationRuleApiOrStr",
    "StatusAwsComputeOptimizerAwsComputeOptimizerApi",
    "StatusAwsComputeOptimizerAwsComputeOptimizerApiOrStr",
    "StatusAwsComputeOptimizerOperationsApi",
    "StatusAwsComputeOptimizerOperationsApiOrStr",
    "StatusCode",
    "StatusCodeOrStr",
    "StatusCreateAutomationRuleRequest",
    "StatusCreateAutomationRuleRequestOrStr",
    "StatusCreateAutomationRuleResponse",
    "StatusCreateAutomationRuleResponseOrStr",
    "StatusOrStr",
    "StatusRecommendationExportJob",
    "StatusRecommendationExportJobOrStr",
    "StatusUpdateAutomationRuleRequest",
    "StatusUpdateAutomationRuleRequestOrStr",
    "StatusUpdateAutomationRuleResponse",
    "StatusUpdateAutomationRuleResponseOrStr",
    "StatusUpdateEnrollmentConfigurationRequest",
    "StatusUpdateEnrollmentConfigurationRequestOrStr",
    "StatusUpdateEnrollmentConfigurationResponse",
    "StatusUpdateEnrollmentConfigurationResponseOrStr",
    "StatusUpdateEnrollmentStatusRequest",
    "StatusUpdateEnrollmentStatusRequestOrStr",
    "StatusVariantNqedln",
    "StatusVariantNqedlnOrStr",
    "StepStatus",
    "StepStatusOrStr",
    "StepType",
    "StepTypeOrStr",
    "StorageFinding",
    "StorageFindingOrStr",
    "StorageFindingReasonCode",
    "StorageFindingReasonCodeOrStr",
    "Threshold",
    "ThresholdOrStr",
    "Type",
    "TypeOrStr",
    "XAmzTarget",
    "XAmzTargetAwsComputeOptimizerAutomationEventApi",
    "XAmzTargetAwsComputeOptimizerAutomationEventApiOrStr",
    "XAmzTargetAwsComputeOptimizerAutomationRuleApi",
    "XAmzTargetAwsComputeOptimizerAutomationRuleApiOrStr",
    "XAmzTargetAwsComputeOptimizerAwsComputeOptimizerApi",
    "XAmzTargetAwsComputeOptimizerAwsComputeOptimizerApiOrStr",
    "XAmzTargetAwsComputeOptimizerOperationsApi",
    "XAmzTargetAwsComputeOptimizerOperationsApiOrStr",
    "XAmzTargetDeleteAutomationRule",
    "XAmzTargetDeleteAutomationRuleOrStr",
    "XAmzTargetDescribeRecommendationExportJobs",
    "XAmzTargetDescribeRecommendationExportJobsOrStr",
    "XAmzTargetDisassociateAccounts",
    "XAmzTargetDisassociateAccountsOrStr",
    "XAmzTargetExportAutoScalingGroupRecommendations",
    "XAmzTargetExportAutoScalingGroupRecommendationsOrStr",
    "XAmzTargetExportEbsVolumeRecommendations",
    "XAmzTargetExportEbsVolumeRecommendationsOrStr",
    "XAmzTargetExportEc2InstanceRecommendations",
    "XAmzTargetExportEc2InstanceRecommendationsOrStr",
    "XAmzTargetExportEcsServiceRecommendations",
    "XAmzTargetExportEcsServiceRecommendationsOrStr",
    "XAmzTargetExportIdleRecommendations",
    "XAmzTargetExportIdleRecommendationsOrStr",
    "XAmzTargetExportLambdaFunctionRecommendations",
    "XAmzTargetExportLambdaFunctionRecommendationsOrStr",
    "XAmzTargetExportLicenseRecommendations",
    "XAmzTargetExportLicenseRecommendationsOrStr",
    "XAmzTargetExportRdsDatabaseRecommendations",
    "XAmzTargetExportRdsDatabaseRecommendationsOrStr",
    "XAmzTargetGetAutoScalingGroupRecommendations",
    "XAmzTargetGetAutoScalingGroupRecommendationsOrStr",
    "XAmzTargetGetAutomationRule",
    "XAmzTargetGetAutomationRuleOrStr",
    "XAmzTargetGetEbsVolumeRecommendations",
    "XAmzTargetGetEbsVolumeRecommendationsOrStr",
    "XAmzTargetGetEc2InstanceRecommendations",
    "XAmzTargetGetEc2InstanceRecommendationsOrStr",
    "XAmzTargetGetEc2RecommendationProjectedMetrics",
    "XAmzTargetGetEc2RecommendationProjectedMetricsOrStr",
    "XAmzTargetGetEcsServiceRecommendationProjectedMetrics",
    "XAmzTargetGetEcsServiceRecommendationProjectedMetricsOrStr",
    "XAmzTargetGetEcsServiceRecommendations",
    "XAmzTargetGetEcsServiceRecommendationsOrStr",
    "XAmzTargetGetEffectiveRecommendationPreferences",
    "XAmzTargetGetEffectiveRecommendationPreferencesOrStr",
    "XAmzTargetGetEnrollmentConfiguration",
    "XAmzTargetGetEnrollmentConfigurationOrStr",
    "XAmzTargetGetEnrollmentStatus",
    "XAmzTargetGetEnrollmentStatusOrStr",
    "XAmzTargetGetEnrollmentStatusesForOrganization",
    "XAmzTargetGetEnrollmentStatusesForOrganizationOrStr",
    "XAmzTargetGetIdleRecommendations",
    "XAmzTargetGetIdleRecommendationsOrStr",
    "XAmzTargetGetLambdaFunctionRecommendations",
    "XAmzTargetGetLambdaFunctionRecommendationsOrStr",
    "XAmzTargetGetLicenseRecommendations",
    "XAmzTargetGetLicenseRecommendationsOrStr",
    "XAmzTargetGetRdsDatabaseRecommendationProjectedMetrics",
    "XAmzTargetGetRdsDatabaseRecommendationProjectedMetricsOrStr",
    "XAmzTargetGetRdsDatabaseRecommendations",
    "XAmzTargetGetRdsDatabaseRecommendationsOrStr",
    "XAmzTargetGetRecommendationPreferences",
    "XAmzTargetGetRecommendationPreferencesOrStr",
    "XAmzTargetGetRecommendationSummaries",
    "XAmzTargetGetRecommendationSummariesOrStr",
    "XAmzTargetListAccounts",
    "XAmzTargetListAccountsOrStr",
    "XAmzTargetListAutomationEventSteps",
    "XAmzTargetListAutomationEventStepsOrStr",
    "XAmzTargetListAutomationEventSummaries",
    "XAmzTargetListAutomationEventSummariesOrStr",
    "XAmzTargetListAutomationEvents",
    "XAmzTargetListAutomationEventsOrStr",
    "XAmzTargetListAutomationRulePreview",
    "XAmzTargetListAutomationRulePreviewOrStr",
    "XAmzTargetListAutomationRulePreviewSummaries",
    "XAmzTargetListAutomationRulePreviewSummariesOrStr",
    "XAmzTargetListAutomationRules",
    "XAmzTargetListAutomationRulesOrStr",
    "XAmzTargetListRecommendedActionSummaries",
    "XAmzTargetListRecommendedActionSummariesOrStr",
    "XAmzTargetListRecommendedActions",
    "XAmzTargetListRecommendedActionsOrStr",
    "XAmzTargetListTagsForResource",
    "XAmzTargetListTagsForResourceOrStr",
    "XAmzTargetOrStr",
    "XAmzTargetPutRecommendationPreferences",
    "XAmzTargetPutRecommendationPreferencesOrStr",
    "XAmzTargetStartAutomationEvent",
    "XAmzTargetStartAutomationEventOrStr",
    "XAmzTargetTagResource",
    "XAmzTargetTagResourceOrStr",
    "XAmzTargetUntagResource",
    "XAmzTargetUntagResourceOrStr",
    "XAmzTargetUpdateAutomationRule",
    "XAmzTargetUpdateAutomationRuleOrStr",
    "XAmzTargetUpdateEnrollmentConfiguration",
    "XAmzTargetUpdateEnrollmentConfigurationOrStr",
    "XAmzTargetUpdateEnrollmentStatus",
    "XAmzTargetUpdateEnrollmentStatusOrStr",
]
