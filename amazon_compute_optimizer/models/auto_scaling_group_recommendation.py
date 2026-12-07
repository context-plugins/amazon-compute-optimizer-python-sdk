from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .auto_scaling_group_configuration import AutoScalingGroupConfiguration, AutoScalingGroupConfigurationDict
from .auto_scaling_group_recommendation_option import (
    AutoScalingGroupRecommendationOption,
    AutoScalingGroupRecommendationOptionDict,
)
from .effective_recommendation_preferences import (
    EffectiveRecommendationPreferences,
    EffectiveRecommendationPreferencesDict,
)
from .enums.current_performance_risk import CurrentPerformanceRiskOrStr
from .enums.finding import FindingOrStr
from .enums.inferred_workload_types_amazon_emr import InferredWorkloadTypesAmazonEmrOrStr
from .gpu_info import GpuInfo, GpuInfoDict
from .utilization_metric import UtilizationMetric, UtilizationMetricDict


class AutoScalingGroupRecommendation(SdkBaseModel):
    account_id: Optional[str] = Field(default=UNSET, alias="accountId")
    """The Amazon Web Services account ID of the Auto Scaling group."""

    auto_scaling_group_arn: Optional[str] = Field(default=UNSET, alias="autoScalingGroupArn")
    """The Amazon Resource Name (ARN) of the Auto Scaling group."""

    auto_scaling_group_name: Optional[str] = Field(default=UNSET, alias="autoScalingGroupName")
    """The name of the Auto Scaling group."""

    finding: Optional[FindingOrStr] = UNSET
    """The finding classification of the Auto Scaling group. Findings for Auto Scaling groups include: NotOptimized —An
    Auto Scaling group is considered not optimized when Compute Optimizer identifies a recommendation that can provide
    better performance for your workload. Optimized —An Auto Scaling group is considered optimized when Compute
    Optimizer determines that the group is correctly provisioned to run your workload based on the chosen instance type.
    For optimized resources, Compute Optimizer might recommend a new generation instance type."""

    utilization_metrics: Optional[list[UtilizationMetric]] = Field(default=UNSET, alias="utilizationMetrics")
    """An array of objects that describe the utilization metrics of the Auto Scaling group."""

    look_back_period_in_days: Optional[float] = Field(default=UNSET, alias="lookBackPeriodInDays")
    """The number of days for which utilization metrics were analyzed for the Auto Scaling group."""

    current_configuration: Optional[AutoScalingGroupConfiguration] = Field(default=UNSET, alias="currentConfiguration")
    current_instance_gpu_info: Optional[GpuInfo] = Field(default=UNSET, alias="currentInstanceGpuInfo")
    recommendation_options: Optional[list[AutoScalingGroupRecommendationOption]] = Field(
        default=UNSET, alias="recommendationOptions"
    )
    """An array of objects that describe the recommendation options for the Auto Scaling group."""

    last_refresh_timestamp: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastRefreshTimestamp")
    """The timestamp of when the Auto Scaling group recommendation was last generated."""

    current_performance_risk: Optional[CurrentPerformanceRiskOrStr] = Field(
        default=UNSET, alias="currentPerformanceRisk"
    )
    """The risk of the current Auto Scaling group not meeting the performance needs of its workloads. The higher the
    risk, the more likely the current Auto Scaling group configuration has insufficient capacity and cannot meet
    workload requirements."""

    effective_recommendation_preferences: Optional[EffectiveRecommendationPreferences] = Field(
        default=UNSET, alias="effectiveRecommendationPreferences"
    )
    inferred_workload_types: Optional[list[InferredWorkloadTypesAmazonEmrOrStr]] = Field(
        default=UNSET, alias="inferredWorkloadTypes"
    )
    """The applications that might be running on the instances in the Auto Scaling group as inferred by Compute
    Optimizer. Compute Optimizer can infer if one of the following applications might be running on the instances:
    AmazonEmr - Infers that Amazon EMR might be running on the instances. ApacheCassandra - Infers that Apache Cassandra
    might be running on the instances. ApacheHadoop - Infers that Apache Hadoop might be running on the instances.
    Memcached - Infers that Memcached might be running on the instances. NGINX - Infers that NGINX might be running on
    the instances. PostgreSql - Infers that P"""


class AutoScalingGroupRecommendationDict(TypedDict):
    account_id: NotRequired[str]
    auto_scaling_group_arn: NotRequired[str]
    auto_scaling_group_name: NotRequired[str]
    finding: NotRequired[FindingOrStr]
    utilization_metrics: NotRequired[list[UtilizationMetricDict]]
    look_back_period_in_days: NotRequired[float]
    current_configuration: NotRequired[AutoScalingGroupConfigurationDict]
    current_instance_gpu_info: NotRequired[GpuInfoDict]
    recommendation_options: NotRequired[list[AutoScalingGroupRecommendationOptionDict]]
    last_refresh_timestamp: NotRequired[RFC3339DateTime]
    current_performance_risk: NotRequired[CurrentPerformanceRiskOrStr]
    effective_recommendation_preferences: NotRequired[EffectiveRecommendationPreferencesDict]
    inferred_workload_types: NotRequired[list[InferredWorkloadTypesAmazonEmrOrStr]]
