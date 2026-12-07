from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class FieldsToExportExportEcsServiceRecommendationsRequest(str, Enum):
    ACCOUNT_ID = "AccountId"
    SERVICE_ARN = "ServiceArn"
    LOOKBACK_PERIOD_IN_DAYS = "LookbackPeriodInDays"
    LAST_REFRESH_TIMESTAMP = "LastRefreshTimestamp"
    LAUNCH_TYPE = "LaunchType"
    CURRENT_PERFORMANCE_RISK = "CurrentPerformanceRisk"
    CURRENT_SERVICE_CONFIGURATION_MEMORY = "CurrentServiceConfigurationMemory"
    CURRENT_SERVICE_CONFIGURATION_CPU = "CurrentServiceConfigurationCpu"
    CURRENT_SERVICE_CONFIGURATION_TASK_DEFINITION_ARN = "CurrentServiceConfigurationTaskDefinitionArn"
    CURRENT_SERVICE_CONFIGURATION_AUTO_SCALING_CONFIGURATION = "CurrentServiceConfigurationAutoScalingConfiguration"
    CURRENT_SERVICE_CONTAINER_CONFIGURATIONS = "CurrentServiceContainerConfigurations"
    UTILIZATION_METRICS_CPU_MAXIMUM = "UtilizationMetricsCpuMaximum"
    UTILIZATION_METRICS_MEMORY_MAXIMUM = "UtilizationMetricsMemoryMaximum"
    FINDING = "Finding"
    FINDING_REASON_CODES = "FindingReasonCodes"
    RECOMMENDATION_OPTIONS_MEMORY = "RecommendationOptionsMemory"
    RECOMMENDATION_OPTIONS_CPU = "RecommendationOptionsCpu"
    RECOMMENDATION_OPTIONS_SAVINGS_OPPORTUNITY_PERCENTAGE = "RecommendationOptionsSavingsOpportunityPercentage"
    RECOMMENDATION_OPTIONS_ESTIMATED_MONTHLY_SAVINGS_CURRENCY = "RecommendationOptionsEstimatedMonthlySavingsCurrency"
    RECOMMENDATION_OPTIONS_ESTIMATED_MONTHLY_SAVINGS_VALUE = "RecommendationOptionsEstimatedMonthlySavingsValue"
    RECOMMENDATION_OPTIONS_CONTAINER_RECOMMENDATIONS = "RecommendationOptionsContainerRecommendations"
    RECOMMENDATION_OPTIONS_PROJECTED_UTILIZATION_METRICS_CPU_MAXIMUM = "RecommendationOptionsProjectedUtilizationMetricsCpuMaximum"
    RECOMMENDATION_OPTIONS_PROJECTED_UTILIZATION_METRICS_MEMORY_MAXIMUM = "RecommendationOptionsProjectedUtilizationMetricsMemoryMaximum"
    TAGS = "Tags"
    EFFECTIVE_RECOMMENDATION_PREFERENCES_SAVINGS_ESTIMATION_MODE = "EffectiveRecommendationPreferencesSavingsEstimationMode"
    RECOMMENDATION_OPTIONS_SAVINGS_OPPORTUNITY_AFTER_DISCOUNTS_PERCENTAGE = "RecommendationOptionsSavingsOpportunityAfterDiscountsPercentage"
    RECOMMENDATION_OPTIONS_ESTIMATED_MONTHLY_SAVINGS_CURRENCY_AFTER_DISCOUNTS = "RecommendationOptionsEstimatedMonthlySavingsCurrencyAfterDiscounts"
    RECOMMENDATION_OPTIONS_ESTIMATED_MONTHLY_SAVINGS_VALUE_AFTER_DISCOUNTS = "RecommendationOptionsEstimatedMonthlySavingsValueAfterDiscounts"
    EFFECTIVE_RECOMMENDATION_PREFERENCES_LOOK_BACK_PERIOD = "EffectiveRecommendationPreferencesLookBackPeriod"

    __str__ = str.__str__


FieldsToExportExportEcsServiceRecommendationsRequestOrStr: TypeAlias = Annotated[
    FieldsToExportExportEcsServiceRecommendationsRequest | str,
    open_enum_validator(FieldsToExportExportEcsServiceRecommendationsRequest),
]
