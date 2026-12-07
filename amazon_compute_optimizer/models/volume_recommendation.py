from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .ebs_effective_recommendation_preferences import (
    EbsEffectiveRecommendationPreferences,
    EbsEffectiveRecommendationPreferencesDict,
)
from .ebs_utilization_metric import EbsUtilizationMetric, EbsUtilizationMetricDict
from .enums.current_performance_risk_volume_recommendation import CurrentPerformanceRiskVolumeRecommendationOrStr
from .enums.finding_volume_recommendation import FindingVolumeRecommendationOrStr
from .tag_model import TagModel, TagModelDict
from .volume_configuration import VolumeConfiguration, VolumeConfigurationDict
from .volume_recommendation_option import VolumeRecommendationOption, VolumeRecommendationOptionDict


class VolumeRecommendation(SdkBaseModel):
    volume_arn: Optional[str] = Field(default=UNSET, alias="volumeArn")
    """The Amazon Resource Name (ARN) of the current volume."""

    account_id: Optional[str] = Field(default=UNSET, alias="accountId")
    """The Amazon Web Services account ID of the volume."""

    current_configuration: Optional[VolumeConfiguration] = Field(default=UNSET, alias="currentConfiguration")
    finding: Optional[FindingVolumeRecommendationOrStr] = UNSET
    """The finding classification of the volume. Findings for volumes include: NotOptimized —A volume is considered not
    optimized when Compute Optimizer identifies a recommendation that can provide better performance for your workload.
    Optimized —An volume is considered optimized when Compute Optimizer determines that the volume is correctly
    provisioned to run your workload based on the chosen volume type. For optimized resources, Compute Optimizer might
    recommend a new generation volume type."""

    utilization_metrics: Optional[list[EbsUtilizationMetric]] = Field(default=UNSET, alias="utilizationMetrics")
    """An array of objects that describe the utilization metrics of the volume."""

    look_back_period_in_days: Optional[float] = Field(default=UNSET, alias="lookBackPeriodInDays")
    """The number of days for which utilization metrics were analyzed for the volume."""

    volume_recommendation_options: Optional[list[VolumeRecommendationOption]] = Field(
        default=UNSET, alias="volumeRecommendationOptions"
    )
    """An array of objects that describe the recommendation options for the volume."""

    last_refresh_timestamp: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastRefreshTimestamp")
    """The timestamp of when the volume recommendation was last generated."""

    current_performance_risk: Optional[CurrentPerformanceRiskVolumeRecommendationOrStr] = Field(
        default=UNSET, alias="currentPerformanceRisk"
    )
    """The risk of the current EBS volume not meeting the performance needs of its workloads. The higher the risk, the
    more likely the current EBS volume doesn't have sufficient capacity."""

    effective_recommendation_preferences: Optional[EbsEffectiveRecommendationPreferences] = Field(
        default=UNSET, alias="effectiveRecommendationPreferences"
    )
    tags: Optional[list[TagModel]] = UNSET
    """A list of tags assigned to your Amazon EBS volume recommendations."""


class VolumeRecommendationDict(TypedDict):
    volume_arn: NotRequired[str]
    account_id: NotRequired[str]
    current_configuration: NotRequired[VolumeConfigurationDict]
    finding: NotRequired[FindingVolumeRecommendationOrStr]
    utilization_metrics: NotRequired[list[EbsUtilizationMetricDict]]
    look_back_period_in_days: NotRequired[float]
    volume_recommendation_options: NotRequired[list[VolumeRecommendationOptionDict]]
    last_refresh_timestamp: NotRequired[RFC3339DateTime]
    current_performance_risk: NotRequired[CurrentPerformanceRiskVolumeRecommendationOrStr]
    effective_recommendation_preferences: NotRequired[EbsEffectiveRecommendationPreferencesDict]
    tags: NotRequired[list[TagModelDict]]
