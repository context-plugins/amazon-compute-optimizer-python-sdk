from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.name_idle_utilization_metric import NameIdleUtilizationMetricOrStr
from .enums.statistic import StatisticOrStr
from .idle_dimension import IdleDimension, IdleDimensionDict


class IdleUtilizationMetric(SdkBaseModel):
    name: Optional[NameIdleUtilizationMetricOrStr] = UNSET
    """The name of the utilization metric."""

    statistic: Optional[StatisticOrStr] = UNSET
    """The statistic of the utilization metric. The Compute Optimizer API, Command Line Interface (CLI), and SDKs return
    utilization metrics using only the Maximum statistic, which is the highest value observed during the specified
    period. The Compute Optimizer console displays graphs for some utilization metrics using the Average statistic,
    which is the value of Sum / SampleCount during the specified period. For more information, see Viewing resource
    recommendations in the Compute Optimizer User Guide. You can also get averaged utilization metric data for your
    resources using Amazon CloudWatch. For"""

    value: Optional[float] = UNSET
    """The value of the utilization metric."""

    dimensions: Optional[list[IdleDimension]] = UNSET
    """The dimensions of the utilization metric."""


class IdleUtilizationMetricDict(TypedDict):
    name: NotRequired[NameIdleUtilizationMetricOrStr]
    statistic: NotRequired[StatisticOrStr]
    value: NotRequired[float]
    dimensions: NotRequired[list[IdleDimensionDict]]
