from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatisticEcsServiceProjectedUtilizationMetric(str, Enum):
    """The statistic of the projected utilization metric. The Compute Optimizer API, Command Line Interface (CLI), and
    SDKs return utilization metrics using only the Maximum statistic, which is the highest value observed during the
    specified period. The Compute Optimizer console displays graphs for some utilization metrics using the Average
    statistic, which is the value of Sum / SampleCount during the specified period. For more information, see Viewing
    resource recommendations in the Compute Optimizer User Guide. You can also get averaged utilization metric data for
    your resources using Amazon CloudW"""

    MAXIMUM = "Maximum"
    AVERAGE = "Average"

    __str__ = str.__str__


StatisticEcsServiceProjectedUtilizationMetricOrStr: TypeAlias = Annotated[
    StatisticEcsServiceProjectedUtilizationMetric | str,
    open_enum_validator(StatisticEcsServiceProjectedUtilizationMetric),
]
