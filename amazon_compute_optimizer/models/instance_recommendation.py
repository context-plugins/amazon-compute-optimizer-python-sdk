from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .effective_recommendation_preferences import (
    EffectiveRecommendationPreferences,
    EffectiveRecommendationPreferencesDict,
)
from .enums.current_performance_risk_instance_recommendation import CurrentPerformanceRiskInstanceRecommendationOrStr
from .enums.finding_instance_recommendation import FindingInstanceRecommendationOrStr
from .enums.finding_reason_code_instance_recommendation import FindingReasonCodeInstanceRecommendationOrStr
from .enums.idle import IdleOrStr
from .enums.inferred_workload_types_amazon_emr import InferredWorkloadTypesAmazonEmrOrStr
from .enums.instance_state import InstanceStateOrStr
from .external_metric_status import ExternalMetricStatus, ExternalMetricStatusDict
from .gpu_info import GpuInfo, GpuInfoDict
from .instance_recommendation_option import InstanceRecommendationOption, InstanceRecommendationOptionDict
from .recommendation_source import RecommendationSource, RecommendationSourceDict
from .tag_model import TagModel, TagModelDict
from .utilization_metric import UtilizationMetric, UtilizationMetricDict


class InstanceRecommendation(SdkBaseModel):
    instance_arn: Optional[str] = Field(default=UNSET, alias="instanceArn")
    """The Amazon Resource Name (ARN) of the current instance."""

    account_id: Optional[str] = Field(default=UNSET, alias="accountId")
    """The Amazon Web Services account ID of the instance."""

    instance_name: Optional[str] = Field(default=UNSET, alias="instanceName")
    """The name of the current instance."""

    current_instance_type: Optional[str] = Field(default=UNSET, alias="currentInstanceType")
    """The instance type of the current instance."""

    finding: Optional[FindingInstanceRecommendationOrStr] = UNSET
    """The finding classification of the instance. Findings for instances include: Underprovisioned —An instance is
    considered under-provisioned when at least one specification of your instance, such as CPU, memory, or network, does
    not meet the performance requirements of your workload. Under-provisioned instances may lead to poor application
    performance. Overprovisioned —An instance is considered over-provisioned when at least one specification of your
    instance, such as CPU, memory, or network, can be sized down while still meeting the performance requirements of
    your workload, and no specification"""

    finding_reason_codes: Optional[list[FindingReasonCodeInstanceRecommendationOrStr]] = Field(
        default=UNSET, alias="findingReasonCodes"
    )
    """The reason for the finding classification of the instance. Finding reason codes for instances include:
    CPUOverprovisioned — The instance’s CPU configuration can be sized down while still meeting the performance
    requirements of your workload. This is identified by analyzing the CPUUtilization metric of the current instance
    during the look-back period. CPUUnderprovisioned — The instance’s CPU configuration doesn't meet the performance
    requirements of your workload and there is an alternative instance type that provides better CPU performance. This
    is identified by analyzing the CPUUtilization me"""

    utilization_metrics: Optional[list[UtilizationMetric]] = Field(default=UNSET, alias="utilizationMetrics")
    """An array of objects that describe the utilization metrics of the instance."""

    look_back_period_in_days: Optional[float] = Field(default=UNSET, alias="lookBackPeriodInDays")
    """The number of days for which utilization metrics were analyzed for the instance."""

    recommendation_options: Optional[list[InstanceRecommendationOption]] = Field(
        default=UNSET, alias="recommendationOptions"
    )
    """An array of objects that describe the recommendation options for the instance."""

    recommendation_sources: Optional[list[RecommendationSource]] = Field(default=UNSET, alias="recommendationSources")
    """An array of objects that describe the source resource of the recommendation."""

    last_refresh_timestamp: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastRefreshTimestamp")
    """The timestamp of when the instance recommendation was last generated."""

    current_performance_risk: Optional[CurrentPerformanceRiskInstanceRecommendationOrStr] = Field(
        default=UNSET, alias="currentPerformanceRisk"
    )
    """The risk of the current instance not meeting the performance needs of its workloads. The higher the risk, the
    more likely the current instance cannot meet the performance requirements of its workload."""

    effective_recommendation_preferences: Optional[EffectiveRecommendationPreferences] = Field(
        default=UNSET, alias="effectiveRecommendationPreferences"
    )
    inferred_workload_types: Optional[list[InferredWorkloadTypesAmazonEmrOrStr]] = Field(
        default=UNSET, alias="inferredWorkloadTypes"
    )
    """The applications that might be running on the instance as inferred by Compute Optimizer. Compute Optimizer can
    infer if one of the following applications might be running on the instance: AmazonEmr - Infers that Amazon EMR
    might be running on the instance. ApacheCassandra - Infers that Apache Cassandra might be running on the instance.
    ApacheHadoop - Infers that Apache Hadoop might be running on the instance. Memcached - Infers that Memcached might
    be running on the instance. NGINX - Infers that NGINX might be running on the instance. PostgreSql - Infers that
    PostgreSQL might be running on the"""

    instance_state: Optional[InstanceStateOrStr] = Field(default=UNSET, alias="instanceState")
    """The state of the instance when the recommendation was generated."""

    tags: Optional[list[TagModel]] = UNSET
    """A list of tags assigned to your Amazon EC2 instance recommendations."""

    external_metric_status: Optional[ExternalMetricStatus] = Field(default=UNSET, alias="externalMetricStatus")
    current_instance_gpu_info: Optional[GpuInfo] = Field(default=UNSET, alias="currentInstanceGpuInfo")
    idle: Optional[IdleOrStr] = UNSET
    """Describes if an Amazon EC2 instance is idle."""


class InstanceRecommendationDict(TypedDict):
    instance_arn: NotRequired[str]
    account_id: NotRequired[str]
    instance_name: NotRequired[str]
    current_instance_type: NotRequired[str]
    finding: NotRequired[FindingInstanceRecommendationOrStr]
    finding_reason_codes: NotRequired[list[FindingReasonCodeInstanceRecommendationOrStr]]
    utilization_metrics: NotRequired[list[UtilizationMetricDict]]
    look_back_period_in_days: NotRequired[float]
    recommendation_options: NotRequired[list[InstanceRecommendationOptionDict]]
    recommendation_sources: NotRequired[list[RecommendationSourceDict]]
    last_refresh_timestamp: NotRequired[RFC3339DateTime]
    current_performance_risk: NotRequired[CurrentPerformanceRiskInstanceRecommendationOrStr]
    effective_recommendation_preferences: NotRequired[EffectiveRecommendationPreferencesDict]
    inferred_workload_types: NotRequired[list[InferredWorkloadTypesAmazonEmrOrStr]]
    instance_state: NotRequired[InstanceStateOrStr]
    tags: NotRequired[list[TagModelDict]]
    external_metric_status: NotRequired[ExternalMetricStatusDict]
    current_instance_gpu_info: NotRequired[GpuInfoDict]
    idle: NotRequired[IdleOrStr]
