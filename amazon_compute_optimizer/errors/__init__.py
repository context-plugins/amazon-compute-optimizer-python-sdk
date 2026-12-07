from .associate_accounts_error import AssociateAccountsErrorBody, associate_accounts_error_mapper
from .create_automation_rule_error import CreateAutomationRuleErrorBody, create_automation_rule_error_mapper
from .delete_automation_rule_error import DeleteAutomationRuleErrorBody, delete_automation_rule_error_mapper
from .delete_recommendation_preferences_error import (
    DeleteRecommendationPreferencesErrorBody,
    delete_recommendation_preferences_error_mapper,
)
from .describe_recommendation_export_jobs_error import (
    DescribeRecommendationExportJobsErrorBody,
    describe_recommendation_export_jobs_error_mapper,
)
from .disassociate_accounts_error import DisassociateAccountsErrorBody, disassociate_accounts_error_mapper
from .export_auto_scaling_group_recommendations_error import (
    ExportAutoScalingGroupRecommendationsErrorBody,
    export_auto_scaling_group_recommendations_error_mapper,
)
from .export_ebs_volume_recommendations_error import (
    ExportEbsVolumeRecommendationsErrorBody,
    export_ebs_volume_recommendations_error_mapper,
)
from .export_ec2_instance_recommendations_error import (
    ExportEc2InstanceRecommendationsErrorBody,
    export_ec2_instance_recommendations_error_mapper,
)
from .export_ecs_service_recommendations_error import (
    ExportEcsServiceRecommendationsErrorBody,
    export_ecs_service_recommendations_error_mapper,
)
from .export_idle_recommendations_error import (
    ExportIdleRecommendationsErrorBody,
    export_idle_recommendations_error_mapper,
)
from .export_lambda_function_recommendations_error import (
    ExportLambdaFunctionRecommendationsErrorBody,
    export_lambda_function_recommendations_error_mapper,
)
from .export_license_recommendations_error import (
    ExportLicenseRecommendationsErrorBody,
    export_license_recommendations_error_mapper,
)
from .export_rds_database_recommendations_error import (
    ExportRdsDatabaseRecommendationsErrorBody,
    export_rds_database_recommendations_error_mapper,
)
from .get_auto_scaling_group_recommendations_error import (
    GetAutoScalingGroupRecommendationsErrorBody,
    get_auto_scaling_group_recommendations_error_mapper,
)
from .get_automation_event_error import GetAutomationEventErrorBody, get_automation_event_error_mapper
from .get_automation_rule_error import GetAutomationRuleErrorBody, get_automation_rule_error_mapper
from .get_ebs_volume_recommendations_error import (
    GetEbsVolumeRecommendationsErrorBody,
    get_ebs_volume_recommendations_error_mapper,
)
from .get_ec2_instance_recommendations_error import (
    GetEc2InstanceRecommendationsErrorBody,
    get_ec2_instance_recommendations_error_mapper,
)
from .get_ec2_recommendation_projected_metrics_error import (
    GetEc2RecommendationProjectedMetricsErrorBody,
    get_ec2_recommendation_projected_metrics_error_mapper,
)
from .get_ecs_service_recommendation_projected_metrics_error import (
    GetEcsServiceRecommendationProjectedMetricsErrorBody,
    get_ecs_service_recommendation_projected_metrics_error_mapper,
)
from .get_ecs_service_recommendations_error import (
    GetEcsServiceRecommendationsErrorBody,
    get_ecs_service_recommendations_error_mapper,
)
from .get_effective_recommendation_preferences_error import (
    GetEffectiveRecommendationPreferencesErrorBody,
    get_effective_recommendation_preferences_error_mapper,
)
from .get_enrollment_configuration_error import (
    GetEnrollmentConfigurationErrorBody,
    get_enrollment_configuration_error_mapper,
)
from .get_enrollment_status_error import GetEnrollmentStatusErrorBody, get_enrollment_status_error_mapper
from .get_enrollment_statuses_for_organization_error import (
    GetEnrollmentStatusesForOrganizationErrorBody,
    get_enrollment_statuses_for_organization_error_mapper,
)
from .get_idle_recommendations_error import GetIdleRecommendationsErrorBody, get_idle_recommendations_error_mapper
from .get_lambda_function_recommendations_error import (
    GetLambdaFunctionRecommendationsErrorBody,
    get_lambda_function_recommendations_error_mapper,
)
from .get_license_recommendations_error import (
    GetLicenseRecommendationsErrorBody,
    get_license_recommendations_error_mapper,
)
from .get_rds_database_recommendation_projected_metrics_error import (
    GetRdsDatabaseRecommendationProjectedMetricsErrorBody,
    get_rds_database_recommendation_projected_metrics_error_mapper,
)
from .get_rds_database_recommendations_error import (
    GetRdsDatabaseRecommendationsErrorBody,
    get_rds_database_recommendations_error_mapper,
)
from .get_recommendation_preferences_error import (
    GetRecommendationPreferencesErrorBody,
    get_recommendation_preferences_error_mapper,
)
from .get_recommendation_summaries_error import (
    GetRecommendationSummariesErrorBody,
    get_recommendation_summaries_error_mapper,
)
from .list_accounts_error import ListAccountsErrorBody, list_accounts_error_mapper
from .list_automation_event_steps_error import (
    ListAutomationEventStepsErrorBody,
    list_automation_event_steps_error_mapper,
)
from .list_automation_event_summaries_error import (
    ListAutomationEventSummariesErrorBody,
    list_automation_event_summaries_error_mapper,
)
from .list_automation_events_error import ListAutomationEventsErrorBody, list_automation_events_error_mapper
from .list_automation_rule_preview_error import (
    ListAutomationRulePreviewErrorBody,
    list_automation_rule_preview_error_mapper,
)
from .list_automation_rule_preview_summaries_error import (
    ListAutomationRulePreviewSummariesErrorBody,
    list_automation_rule_preview_summaries_error_mapper,
)
from .list_automation_rules_error import ListAutomationRulesErrorBody, list_automation_rules_error_mapper
from .list_recommended_action_summaries_error import (
    ListRecommendedActionSummariesErrorBody,
    list_recommended_action_summaries_error_mapper,
)
from .list_recommended_actions_error import ListRecommendedActionsErrorBody, list_recommended_actions_error_mapper
from .list_tags_for_resource_error import ListTagsForResourceErrorBody, list_tags_for_resource_error_mapper
from .put_recommendation_preferences_error import (
    PutRecommendationPreferencesErrorBody,
    put_recommendation_preferences_error_mapper,
)
from .rollback_automation_event_error import RollbackAutomationEventErrorBody, rollback_automation_event_error_mapper
from .start_automation_event_error import StartAutomationEventErrorBody, start_automation_event_error_mapper
from .tag_resource_error import TagResourceErrorBody, tag_resource_error_mapper
from .untag_resource_error import UntagResourceErrorBody, untag_resource_error_mapper
from .update_automation_rule_error import UpdateAutomationRuleErrorBody, update_automation_rule_error_mapper
from .update_enrollment_configuration_error import (
    UpdateEnrollmentConfigurationErrorBody,
    update_enrollment_configuration_error_mapper,
)
from .update_enrollment_status_error import UpdateEnrollmentStatusErrorBody, update_enrollment_status_error_mapper

__all__ = [
    "AssociateAccountsErrorBody",
    "CreateAutomationRuleErrorBody",
    "DeleteAutomationRuleErrorBody",
    "DeleteRecommendationPreferencesErrorBody",
    "DescribeRecommendationExportJobsErrorBody",
    "DisassociateAccountsErrorBody",
    "ExportAutoScalingGroupRecommendationsErrorBody",
    "ExportEbsVolumeRecommendationsErrorBody",
    "ExportEc2InstanceRecommendationsErrorBody",
    "ExportEcsServiceRecommendationsErrorBody",
    "ExportIdleRecommendationsErrorBody",
    "ExportLambdaFunctionRecommendationsErrorBody",
    "ExportLicenseRecommendationsErrorBody",
    "ExportRdsDatabaseRecommendationsErrorBody",
    "GetAutoScalingGroupRecommendationsErrorBody",
    "GetAutomationEventErrorBody",
    "GetAutomationRuleErrorBody",
    "GetEbsVolumeRecommendationsErrorBody",
    "GetEc2InstanceRecommendationsErrorBody",
    "GetEc2RecommendationProjectedMetricsErrorBody",
    "GetEcsServiceRecommendationProjectedMetricsErrorBody",
    "GetEcsServiceRecommendationsErrorBody",
    "GetEffectiveRecommendationPreferencesErrorBody",
    "GetEnrollmentConfigurationErrorBody",
    "GetEnrollmentStatusErrorBody",
    "GetEnrollmentStatusesForOrganizationErrorBody",
    "GetIdleRecommendationsErrorBody",
    "GetLambdaFunctionRecommendationsErrorBody",
    "GetLicenseRecommendationsErrorBody",
    "GetRdsDatabaseRecommendationProjectedMetricsErrorBody",
    "GetRdsDatabaseRecommendationsErrorBody",
    "GetRecommendationPreferencesErrorBody",
    "GetRecommendationSummariesErrorBody",
    "ListAccountsErrorBody",
    "ListAutomationEventStepsErrorBody",
    "ListAutomationEventSummariesErrorBody",
    "ListAutomationEventsErrorBody",
    "ListAutomationRulePreviewErrorBody",
    "ListAutomationRulePreviewSummariesErrorBody",
    "ListAutomationRulesErrorBody",
    "ListRecommendedActionSummariesErrorBody",
    "ListRecommendedActionsErrorBody",
    "ListTagsForResourceErrorBody",
    "PutRecommendationPreferencesErrorBody",
    "RollbackAutomationEventErrorBody",
    "StartAutomationEventErrorBody",
    "TagResourceErrorBody",
    "UntagResourceErrorBody",
    "UpdateAutomationRuleErrorBody",
    "UpdateEnrollmentConfigurationErrorBody",
    "UpdateEnrollmentStatusErrorBody",
    "associate_accounts_error_mapper",
    "create_automation_rule_error_mapper",
    "delete_automation_rule_error_mapper",
    "delete_recommendation_preferences_error_mapper",
    "describe_recommendation_export_jobs_error_mapper",
    "disassociate_accounts_error_mapper",
    "export_auto_scaling_group_recommendations_error_mapper",
    "export_ebs_volume_recommendations_error_mapper",
    "export_ec2_instance_recommendations_error_mapper",
    "export_ecs_service_recommendations_error_mapper",
    "export_idle_recommendations_error_mapper",
    "export_lambda_function_recommendations_error_mapper",
    "export_license_recommendations_error_mapper",
    "export_rds_database_recommendations_error_mapper",
    "get_auto_scaling_group_recommendations_error_mapper",
    "get_automation_event_error_mapper",
    "get_automation_rule_error_mapper",
    "get_ebs_volume_recommendations_error_mapper",
    "get_ec2_instance_recommendations_error_mapper",
    "get_ec2_recommendation_projected_metrics_error_mapper",
    "get_ecs_service_recommendation_projected_metrics_error_mapper",
    "get_ecs_service_recommendations_error_mapper",
    "get_effective_recommendation_preferences_error_mapper",
    "get_enrollment_configuration_error_mapper",
    "get_enrollment_status_error_mapper",
    "get_enrollment_statuses_for_organization_error_mapper",
    "get_idle_recommendations_error_mapper",
    "get_lambda_function_recommendations_error_mapper",
    "get_license_recommendations_error_mapper",
    "get_rds_database_recommendation_projected_metrics_error_mapper",
    "get_rds_database_recommendations_error_mapper",
    "get_recommendation_preferences_error_mapper",
    "get_recommendation_summaries_error_mapper",
    "list_accounts_error_mapper",
    "list_automation_event_steps_error_mapper",
    "list_automation_event_summaries_error_mapper",
    "list_automation_events_error_mapper",
    "list_automation_rule_preview_error_mapper",
    "list_automation_rule_preview_summaries_error_mapper",
    "list_automation_rules_error_mapper",
    "list_recommended_action_summaries_error_mapper",
    "list_recommended_actions_error_mapper",
    "list_tags_for_resource_error_mapper",
    "put_recommendation_preferences_error_mapper",
    "rollback_automation_event_error_mapper",
    "start_automation_event_error_mapper",
    "tag_resource_error_mapper",
    "untag_resource_error_mapper",
    "update_automation_rule_error_mapper",
    "update_enrollment_configuration_error_mapper",
    "update_enrollment_status_error_mapper",
]
