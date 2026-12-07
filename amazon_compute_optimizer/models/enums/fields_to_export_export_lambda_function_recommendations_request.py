from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class FieldsToExportExportLambdaFunctionRecommendationsRequest(str, Enum):
    ACCOUNT_ID = "AccountId"
    FUNCTION_ARN = "FunctionArn"
    FUNCTION_VERSION = "FunctionVersion"
    FINDING = "Finding"
    FINDING_REASON_CODES = "FindingReasonCodes"
    NUMBER_OF_INVOCATIONS = "NumberOfInvocations"
    UTILIZATION_METRICS_DURATION_MAXIMUM = "UtilizationMetricsDurationMaximum"
    UTILIZATION_METRICS_DURATION_AVERAGE = "UtilizationMetricsDurationAverage"
    UTILIZATION_METRICS_MEMORY_MAXIMUM = "UtilizationMetricsMemoryMaximum"
    UTILIZATION_METRICS_MEMORY_AVERAGE = "UtilizationMetricsMemoryAverage"
    LOOKBACK_PERIOD_IN_DAYS = "LookbackPeriodInDays"
    CURRENT_CONFIGURATION_MEMORY_SIZE = "CurrentConfigurationMemorySize"
    CURRENT_CONFIGURATION_TIMEOUT = "CurrentConfigurationTimeout"
    CURRENT_COST_TOTAL = "CurrentCostTotal"
    CURRENT_COST_AVERAGE = "CurrentCostAverage"
    RECOMMENDATION_OPTIONS_CONFIGURATION_MEMORY_SIZE = "RecommendationOptionsConfigurationMemorySize"
    RECOMMENDATION_OPTIONS_COST_LOW = "RecommendationOptionsCostLow"
    RECOMMENDATION_OPTIONS_COST_HIGH = "RecommendationOptionsCostHigh"
    RECOMMENDATION_OPTIONS_PROJECTED_UTILIZATION_METRICS_DURATION_LOWER_BOUND = "RecommendationOptionsProjectedUtilizationMetricsDurationLowerBound"
    RECOMMENDATION_OPTIONS_PROJECTED_UTILIZATION_METRICS_DURATION_UPPER_BOUND = "RecommendationOptionsProjectedUtilizationMetricsDurationUpperBound"
    RECOMMENDATION_OPTIONS_PROJECTED_UTILIZATION_METRICS_DURATION_EXPECTED = "RecommendationOptionsProjectedUtilizationMetricsDurationExpected"
    LAST_REFRESH_TIMESTAMP = "LastRefreshTimestamp"
    CURRENT_PERFORMANCE_RISK = "CurrentPerformanceRisk"
    RECOMMENDATION_OPTIONS_SAVINGS_OPPORTUNITY_PERCENTAGE = "RecommendationOptionsSavingsOpportunityPercentage"
    RECOMMENDATION_OPTIONS_ESTIMATED_MONTHLY_SAVINGS_CURRENCY = "RecommendationOptionsEstimatedMonthlySavingsCurrency"
    RECOMMENDATION_OPTIONS_ESTIMATED_MONTHLY_SAVINGS_VALUE = "RecommendationOptionsEstimatedMonthlySavingsValue"
    TAGS = "Tags"
    EFFECTIVE_RECOMMENDATION_PREFERENCES_SAVINGS_ESTIMATION_MODE = "EffectiveRecommendationPreferencesSavingsEstimationMode"
    RECOMMENDATION_OPTIONS_SAVINGS_OPPORTUNITY_AFTER_DISCOUNTS_PERCENTAGE = "RecommendationOptionsSavingsOpportunityAfterDiscountsPercentage"
    RECOMMENDATION_OPTIONS_ESTIMATED_MONTHLY_SAVINGS_CURRENCY_AFTER_DISCOUNTS = "RecommendationOptionsEstimatedMonthlySavingsCurrencyAfterDiscounts"
    RECOMMENDATION_OPTIONS_ESTIMATED_MONTHLY_SAVINGS_VALUE_AFTER_DISCOUNTS = "RecommendationOptionsEstimatedMonthlySavingsValueAfterDiscounts"

    __str__ = str.__str__


FieldsToExportExportLambdaFunctionRecommendationsRequestOrStr: TypeAlias = Annotated[
    FieldsToExportExportLambdaFunctionRecommendationsRequest | str,
    open_enum_validator(FieldsToExportExportLambdaFunctionRecommendationsRequest),
]
