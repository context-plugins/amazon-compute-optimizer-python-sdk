from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.name import NameOrStr
from .enums.statistic import StatisticOrStr


class UtilizationMetric(SdkBaseModel):
    name: Optional[NameOrStr] = UNSET
    """The name of the utilization metric. The following utilization metrics are available: Cpu - The percentage of
    allocated EC2 compute units that are currently in use on the instance. This metric identifies the processing power
    required to run an application on the instance. Depending on the instance type, tools in your operating system can
    show a lower percentage than CloudWatch when the instance is not allocated a full processor core. Units: Percent
    Memory - The percentage of memory that is currently in use on the instance. This metric identifies the amount of
    memory required to run an applicati"""

    statistic: Optional[StatisticOrStr] = UNSET
    """The statistic of the utilization metric. The Compute Optimizer API, Command Line Interface (CLI), and SDKs return
    utilization metrics using only the Maximum statistic, which is the highest value observed during the specified
    period. The Compute Optimizer console displays graphs for some utilization metrics using the Average statistic,
    which is the value of Sum / SampleCount during the specified period. For more information, see Viewing resource
    recommendations in the Compute Optimizer User Guide. You can also get averaged utilization metric data for your
    resources using Amazon CloudWatch. For"""

    value: Optional[float] = UNSET
    """The value of the utilization metric."""


class UtilizationMetricDict(TypedDict):
    name: NotRequired[NameOrStr]
    statistic: NotRequired[StatisticOrStr]
    value: NotRequired[float]
