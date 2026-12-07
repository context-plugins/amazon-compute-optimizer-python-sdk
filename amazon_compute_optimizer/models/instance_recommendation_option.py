from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.migration_effort import MigrationEffortOrStr
from .enums.platform_difference import PlatformDifferenceOrStr
from .gpu_info import GpuInfo, GpuInfoDict
from .instance_savings_opportunity_after_discounts import (
    InstanceSavingsOpportunityAfterDiscounts,
    InstanceSavingsOpportunityAfterDiscountsDict,
)
from .savings_opportunity import SavingsOpportunity, SavingsOpportunityDict
from .utilization_metric import UtilizationMetric, UtilizationMetricDict


class InstanceRecommendationOption(SdkBaseModel):
    instance_type: Optional[str] = Field(default=UNSET, alias="instanceType")
    """The instance type of the instance recommendation."""

    instance_gpu_info: Optional[GpuInfo] = Field(default=UNSET, alias="instanceGpuInfo")
    projected_utilization_metrics: Optional[list[UtilizationMetric]] = Field(
        default=UNSET, alias="projectedUtilizationMetrics"
    )
    """An array of objects that describe the projected utilization metrics of the instance recommendation option. The
    Cpu and Memory metrics are the only projected utilization metrics returned. Additionally, the Memory metric is
    returned only for resources that have the unified CloudWatch agent installed on them. For more information, see
    Enabling Memory Utilization with the CloudWatch Agent."""

    platform_differences: Optional[list[PlatformDifferenceOrStr]] = Field(default=UNSET, alias="platformDifferences")
    """Describes the configuration differences between the current instance and the recommended instance type. You
    should consider the configuration differences before migrating your workloads from the current instance to the
    recommended instance type. The Change the instance type guide for Linux and Change the instance type guide for
    Windows provide general guidance for getting started with an instance migration. Platform differences include:
    Hypervisor — The hypervisor of the recommended instance type is different than that of the current instance. For
    example, the recommended instance type uses a"""

    performance_risk: Optional[float] = Field(default=UNSET, alias="performanceRisk")
    """The performance risk of the instance recommendation option. Performance risk indicates the likelihood of the
    recommended instance type not meeting the resource needs of your workload. Compute Optimizer calculates an
    individual performance risk score for each specification of the recommended instance, including CPU, memory, EBS
    throughput, EBS IOPS, disk throughput, disk IOPS, network throughput, and network PPS. The performance risk of the
    recommended instance is calculated as the maximum performance risk score across the analyzed resource
    specifications. The value ranges from 0 - 4, with 0 me"""

    rank: Optional[int] = UNSET
    """The rank of the instance recommendation option. The top recommendation option is ranked as 1."""

    savings_opportunity: Optional[SavingsOpportunity] = Field(default=UNSET, alias="savingsOpportunity")
    savings_opportunity_after_discounts: Optional[InstanceSavingsOpportunityAfterDiscounts] = Field(
        default=UNSET, alias="savingsOpportunityAfterDiscounts"
    )
    migration_effort: Optional[MigrationEffortOrStr] = Field(default=UNSET, alias="migrationEffort")
    """The level of effort required to migrate from the current instance type to the recommended instance type. For
    example, the migration effort is Low if Amazon EMR is the inferred workload type and an Amazon Web Services Graviton
    instance type is recommended. The migration effort is Medium if a workload type couldn't be inferred but an Amazon
    Web Services Graviton instance type is recommended. The migration effort is VeryLow if both the current and
    recommended instance types are of the same CPU architecture."""


class InstanceRecommendationOptionDict(TypedDict):
    instance_type: NotRequired[str]
    instance_gpu_info: NotRequired[GpuInfoDict]
    projected_utilization_metrics: NotRequired[list[UtilizationMetricDict]]
    platform_differences: NotRequired[list[PlatformDifferenceOrStr]]
    performance_risk: NotRequired[float]
    rank: NotRequired[int]
    savings_opportunity: NotRequired[SavingsOpportunityDict]
    savings_opportunity_after_discounts: NotRequired[InstanceSavingsOpportunityAfterDiscountsDict]
    migration_effort: NotRequired[MigrationEffortOrStr]
