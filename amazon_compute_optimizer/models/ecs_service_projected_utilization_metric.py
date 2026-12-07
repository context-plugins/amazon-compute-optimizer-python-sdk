from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.name_ecs_service_projected_utilization_metric import NameEcsServiceProjectedUtilizationMetricOrStr
from .enums.statistic_ecs_service_projected_utilization_metric import StatisticEcsServiceProjectedUtilizationMetricOrStr


class EcsServiceProjectedUtilizationMetric(SdkBaseModel):
    name: Optional[NameEcsServiceProjectedUtilizationMetricOrStr] = UNSET
    """The name of the projected utilization metric. The following utilization metrics are available: Cpu — The
    percentage of allocated compute units that are currently in use on the service tasks. Memory — The percentage of
    memory that's currently in use on the service tasks."""

    statistic: Optional[StatisticEcsServiceProjectedUtilizationMetricOrStr] = UNSET
    """The statistic of the projected utilization metric. The Compute Optimizer API, Command Line Interface (CLI), and
    SDKs return utilization metrics using only the Maximum statistic, which is the highest value observed during the
    specified period. The Compute Optimizer console displays graphs for some utilization metrics using the Average
    statistic, which is the value of Sum / SampleCount during the specified period. For more information, see Viewing
    resource recommendations in the Compute Optimizer User Guide. You can also get averaged utilization metric data for
    your resources using Amazon CloudW"""

    lower_bound_value: Optional[float] = Field(default=UNSET, alias="lowerBoundValue")
    """The lower bound values for the projected utilization metrics."""

    upper_bound_value: Optional[float] = Field(default=UNSET, alias="upperBoundValue")
    """The upper bound values for the projected utilization metrics."""


class EcsServiceProjectedUtilizationMetricDict(TypedDict):
    name: NotRequired[NameEcsServiceProjectedUtilizationMetricOrStr]
    statistic: NotRequired[StatisticEcsServiceProjectedUtilizationMetricOrStr]
    lower_bound_value: NotRequired[float]
    upper_bound_value: NotRequired[float]
