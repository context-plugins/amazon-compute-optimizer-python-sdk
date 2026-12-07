from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .ecs_effective_recommendation_preferences import (
    EcsEffectiveRecommendationPreferences,
    EcsEffectiveRecommendationPreferencesDict,
)
from .ecs_service_recommendation_option import EcsServiceRecommendationOption, EcsServiceRecommendationOptionDict
from .ecs_service_utilization_metric import EcsServiceUtilizationMetric, EcsServiceUtilizationMetricDict
from .enums.current_performance_risk_ecs_service_recommendation import (
    CurrentPerformanceRiskEcsServiceRecommendationOrStr,
)
from .enums.finding_ecs_service_recommendation import FindingEcsServiceRecommendationOrStr
from .enums.finding_reason_code import FindingReasonCodeOrStr
from .enums.launch_type import LaunchTypeOrStr
from .service_configuration import ServiceConfiguration, ServiceConfigurationDict
from .tag_model import TagModel, TagModelDict


class EcsServiceRecommendation(SdkBaseModel):
    service_arn: Optional[str] = Field(default=UNSET, alias="serviceArn")
    """The Amazon Resource Name (ARN) of the current Amazon ECS service. The following is the format of the ARN:
    arn:aws:ecs:region:aws_account_id:service/cluster-name/service-name"""

    account_id: Optional[str] = Field(default=UNSET, alias="accountId")
    """The Amazon Web Services account ID of the Amazon ECS service."""

    current_service_configuration: Optional[ServiceConfiguration] = Field(
        default=UNSET, alias="currentServiceConfiguration"
    )
    utilization_metrics: Optional[list[EcsServiceUtilizationMetric]] = Field(default=UNSET, alias="utilizationMetrics")
    """An array of objects that describe the utilization metrics of the Amazon ECS service."""

    lookback_period_in_days: Optional[float] = Field(default=UNSET, alias="lookbackPeriodInDays")
    """The number of days the Amazon ECS service utilization metrics were analyzed."""

    launch_type: Optional[LaunchTypeOrStr] = Field(default=UNSET, alias="launchType")
    """The launch type the Amazon ECS service is using. Compute Optimizer only supports the Fargate launch type."""

    last_refresh_timestamp: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastRefreshTimestamp")
    """The timestamp of when the Amazon ECS service recommendation was last generated."""

    finding: Optional[FindingEcsServiceRecommendationOrStr] = UNSET
    """The finding classification of an Amazon ECS service. Findings for Amazon ECS services include: Underprovisioned —
    When Compute Optimizer detects that there’s not enough memory or CPU, an Amazon ECS service is considered
    under-provisioned. An under-provisioned service might result in poor application performance. Overprovisioned — When
    Compute Optimizer detects that there’s excessive memory or CPU, an Amazon ECS service is considered
    over-provisioned. An over-provisioned service might result in additional infrastructure costs. Optimized — When both
    the CPU and memory of your Amazon ECS service"""

    finding_reason_codes: Optional[list[FindingReasonCodeOrStr]] = Field(default=UNSET, alias="findingReasonCodes")
    """The reason for the finding classification of an Amazon ECS service. Finding reason codes for Amazon ECS services
    include: CPUUnderprovisioned — The service CPU configuration can be sized up to enhance the performance of your
    workload. This is identified by analyzing the CPUUtilization metric of the current service during the look-back
    period. CPUOverprovisioned — The service CPU configuration can be sized down while still meeting the performance
    requirements of your workload. This is identified by analyzing the CPUUtilization metric of the current service
    during the look-back period. MemoryUnd"""

    service_recommendation_options: Optional[list[EcsServiceRecommendationOption]] = Field(
        default=UNSET, alias="serviceRecommendationOptions"
    )
    """An array of objects that describe the recommendation options for the Amazon ECS service."""

    current_performance_risk: Optional[CurrentPerformanceRiskEcsServiceRecommendationOrStr] = Field(
        default=UNSET, alias="currentPerformanceRisk"
    )
    """The risk of the current Amazon ECS service not meeting the performance needs of its workloads. The higher the
    risk, the more likely the current service can't meet the performance requirements of its workload."""

    effective_recommendation_preferences: Optional[EcsEffectiveRecommendationPreferences] = Field(
        default=UNSET, alias="effectiveRecommendationPreferences"
    )
    tags: Optional[list[TagModel]] = UNSET
    """A list of tags assigned to your Amazon ECS service recommendations."""


class EcsServiceRecommendationDict(TypedDict):
    service_arn: NotRequired[str]
    account_id: NotRequired[str]
    current_service_configuration: NotRequired[ServiceConfigurationDict]
    utilization_metrics: NotRequired[list[EcsServiceUtilizationMetricDict]]
    lookback_period_in_days: NotRequired[float]
    launch_type: NotRequired[LaunchTypeOrStr]
    last_refresh_timestamp: NotRequired[RFC3339DateTime]
    finding: NotRequired[FindingEcsServiceRecommendationOrStr]
    finding_reason_codes: NotRequired[list[FindingReasonCodeOrStr]]
    service_recommendation_options: NotRequired[list[EcsServiceRecommendationOptionDict]]
    current_performance_risk: NotRequired[CurrentPerformanceRiskEcsServiceRecommendationOrStr]
    effective_recommendation_preferences: NotRequired[EcsEffectiveRecommendationPreferencesDict]
    tags: NotRequired[list[TagModelDict]]
