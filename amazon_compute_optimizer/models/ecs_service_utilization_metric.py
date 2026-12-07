from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.name_ecs_service_utilization_metric import NameEcsServiceUtilizationMetricOrStr
from .enums.statistic import StatisticOrStr


class EcsServiceUtilizationMetric(SdkBaseModel):
    name: Optional[NameEcsServiceUtilizationMetricOrStr] = UNSET
    """The name of the utilization metric. The following utilization metrics are available: Cpu — The amount of CPU
    capacity that's used in the service. Memory — The amount of memory that's used in the service."""

    statistic: Optional[StatisticOrStr] = UNSET
    """The statistic of the utilization metric. The Compute Optimizer API, Command Line Interface (CLI), and SDKs return
    utilization metrics using only the Maximum statistic, which is the highest value observed during the specified
    period. The Compute Optimizer console displays graphs for some utilization metrics using the Average statistic,
    which is the value of Sum / SampleCount during the specified period. For more information, see Viewing resource
    recommendations in the Compute Optimizer User Guide. You can also get averaged utilization metric data for your
    resources using Amazon CloudWatch. For"""

    value: Optional[float] = UNSET
    """The value of the utilization metric."""


class EcsServiceUtilizationMetricDict(TypedDict):
    name: NotRequired[NameEcsServiceUtilizationMetricOrStr]
    statistic: NotRequired[StatisticOrStr]
    value: NotRequired[float]
