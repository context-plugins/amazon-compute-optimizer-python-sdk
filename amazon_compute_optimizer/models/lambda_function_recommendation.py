from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.current_performance_risk_lambda_function_recommendation import (
    CurrentPerformanceRiskLambdaFunctionRecommendationOrStr,
)
from .enums.finding_lambda_function_recommendation import FindingLambdaFunctionRecommendationOrStr
from .enums.finding_reason_code_lambda_function_recommendation import FindingReasonCodeLambdaFunctionRecommendationOrStr
from .lambda_effective_recommendation_preferences import (
    LambdaEffectiveRecommendationPreferences,
    LambdaEffectiveRecommendationPreferencesDict,
)
from .lambda_function_memory_recommendation_option import (
    LambdaFunctionMemoryRecommendationOption,
    LambdaFunctionMemoryRecommendationOptionDict,
)
from .lambda_function_utilization_metric import LambdaFunctionUtilizationMetric, LambdaFunctionUtilizationMetricDict
from .tag_model import TagModel, TagModelDict


class LambdaFunctionRecommendation(SdkBaseModel):
    function_arn: Optional[str] = Field(default=UNSET, alias="functionArn")
    """The Amazon Resource Name (ARN) of the current function."""

    function_version: Optional[str] = Field(default=UNSET, alias="functionVersion")
    """The version number of the current function."""

    account_id: Optional[str] = Field(default=UNSET, alias="accountId")
    """The Amazon Web Services account ID of the function."""

    current_memory_size: Optional[int] = Field(default=UNSET, alias="currentMemorySize")
    """The amount of memory, in MB, that's allocated to the current function."""

    number_of_invocations: Optional[int] = Field(default=UNSET, alias="numberOfInvocations")
    """The number of times your function code was applied during the look-back period."""

    utilization_metrics: Optional[list[LambdaFunctionUtilizationMetric]] = Field(
        default=UNSET, alias="utilizationMetrics"
    )
    """An array of objects that describe the utilization metrics of the function."""

    lookback_period_in_days: Optional[float] = Field(default=UNSET, alias="lookbackPeriodInDays")
    """The number of days for which utilization metrics were analyzed for the function."""

    last_refresh_timestamp: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastRefreshTimestamp")
    """The timestamp of when the function recommendation was last generated."""

    finding: Optional[FindingLambdaFunctionRecommendationOrStr] = UNSET
    """The finding classification of the function. Findings for functions include: Optimized — The function is correctly
    provisioned to run your workload based on its current configuration and its utilization history. This finding
    classification does not include finding reason codes. NotOptimized — The function is performing at a higher level
    (over-provisioned) or at a lower level (under-provisioned) than required for your workload because its current
    configuration is not optimal. Over-provisioned resources might lead to unnecessary infrastructure cost, and
    under-provisioned resources might lead to p"""

    finding_reason_codes: Optional[list[FindingReasonCodeLambdaFunctionRecommendationOrStr]] = Field(
        default=UNSET, alias="findingReasonCodes"
    )
    """The reason for the finding classification of the function. Functions that have a finding classification of
    Optimized don't have a finding reason code. Finding reason codes for functions include: MemoryOverprovisioned — The
    function is over-provisioned when its memory configuration can be sized down while still meeting the performance
    requirements of your workload. An over-provisioned function might lead to unnecessary infrastructure cost. This
    finding reason code is part of the NotOptimized finding classification. MemoryUnderprovisioned — The function is
    under-provisioned when its memory confi"""

    memory_size_recommendation_options: Optional[list[LambdaFunctionMemoryRecommendationOption]] = Field(
        default=UNSET, alias="memorySizeRecommendationOptions"
    )
    """An array of objects that describe the memory configuration recommendation options for the function."""

    current_performance_risk: Optional[CurrentPerformanceRiskLambdaFunctionRecommendationOrStr] = Field(
        default=UNSET, alias="currentPerformanceRisk"
    )
    """The risk of the current Lambda function not meeting the performance needs of its workloads. The higher the risk,
    the more likely the current Lambda function requires more memory."""

    effective_recommendation_preferences: Optional[LambdaEffectiveRecommendationPreferences] = Field(
        default=UNSET, alias="effectiveRecommendationPreferences"
    )
    tags: Optional[list[TagModel]] = UNSET
    """A list of tags assigned to your Lambda function recommendations."""


class LambdaFunctionRecommendationDict(TypedDict):
    function_arn: NotRequired[str]
    function_version: NotRequired[str]
    account_id: NotRequired[str]
    current_memory_size: NotRequired[int]
    number_of_invocations: NotRequired[int]
    utilization_metrics: NotRequired[list[LambdaFunctionUtilizationMetricDict]]
    lookback_period_in_days: NotRequired[float]
    last_refresh_timestamp: NotRequired[RFC3339DateTime]
    finding: NotRequired[FindingLambdaFunctionRecommendationOrStr]
    finding_reason_codes: NotRequired[list[FindingReasonCodeLambdaFunctionRecommendationOrStr]]
    memory_size_recommendation_options: NotRequired[list[LambdaFunctionMemoryRecommendationOptionDict]]
    current_performance_risk: NotRequired[CurrentPerformanceRiskLambdaFunctionRecommendationOrStr]
    effective_recommendation_preferences: NotRequired[LambdaEffectiveRecommendationPreferencesDict]
    tags: NotRequired[list[TagModelDict]]
