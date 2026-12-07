from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .auto_scaling_group_configuration import AutoScalingGroupConfiguration, AutoScalingGroupConfigurationDict
from .auto_scaling_group_savings_opportunity_after_discounts import (
    AutoScalingGroupSavingsOpportunityAfterDiscounts,
    AutoScalingGroupSavingsOpportunityAfterDiscountsDict,
)
from .enums.migration_effort import MigrationEffortOrStr
from .gpu_info import GpuInfo, GpuInfoDict
from .savings_opportunity import SavingsOpportunity, SavingsOpportunityDict
from .utilization_metric import UtilizationMetric, UtilizationMetricDict


class AutoScalingGroupRecommendationOption(SdkBaseModel):
    configuration: Optional[AutoScalingGroupConfiguration] = UNSET
    instance_gpu_info: Optional[GpuInfo] = Field(default=UNSET, alias="instanceGpuInfo")
    projected_utilization_metrics: Optional[list[UtilizationMetric]] = Field(
        default=UNSET, alias="projectedUtilizationMetrics"
    )
    """An array of objects that describe the projected utilization metrics of the Auto Scaling group recommendation
    option. The Cpu and Memory metrics are the only projected utilization metrics returned. Additionally, the Memory
    metric is returned only for resources that have the unified CloudWatch agent installed on them. For more
    information, see Enabling Memory Utilization with the CloudWatch Agent."""

    performance_risk: Optional[float] = Field(default=UNSET, alias="performanceRisk")
    """The performance risk of the Auto Scaling group configuration recommendation. Performance risk indicates the
    likelihood of the recommended instance type not meeting the resource needs of your workload. Compute Optimizer
    calculates an individual performance risk score for each specification of the recommended instance, including CPU,
    memory, EBS throughput, EBS IOPS, disk throughput, disk IOPS, network throughput, and network PPS. The performance
    risk of the recommended instance is calculated as the maximum performance risk score across the analyzed resource
    specifications. The value ranges from"""

    rank: Optional[int] = UNSET
    """The rank of the Auto Scaling group recommendation option. The top recommendation option is ranked as 1."""

    savings_opportunity: Optional[SavingsOpportunity] = Field(default=UNSET, alias="savingsOpportunity")
    savings_opportunity_after_discounts: Optional[AutoScalingGroupSavingsOpportunityAfterDiscounts] = Field(
        default=UNSET, alias="savingsOpportunityAfterDiscounts"
    )
    migration_effort: Optional[MigrationEffortOrStr] = Field(default=UNSET, alias="migrationEffort")
    """The level of effort required to migrate from the current instance type to the recommended instance type. For
    example, the migration effort is Low if Amazon EMR is the inferred workload type and an Amazon Web Services Graviton
    instance type is recommended. The migration effort is Medium if a workload type couldn't be inferred but an Amazon
    Web Services Graviton instance type is recommended. The migration effort is VeryLow if both the current and
    recommended instance types are of the same CPU architecture."""


class AutoScalingGroupRecommendationOptionDict(TypedDict):
    configuration: NotRequired[AutoScalingGroupConfigurationDict]
    instance_gpu_info: NotRequired[GpuInfoDict]
    projected_utilization_metrics: NotRequired[list[UtilizationMetricDict]]
    performance_risk: NotRequired[float]
    rank: NotRequired[int]
    savings_opportunity: NotRequired[SavingsOpportunityDict]
    savings_opportunity_after_discounts: NotRequired[AutoScalingGroupSavingsOpportunityAfterDiscountsDict]
    migration_effort: NotRequired[MigrationEffortOrStr]
