from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.name_lambda_function_utilization_metric import NameLambdaFunctionUtilizationMetricOrStr
from .enums.statistic import StatisticOrStr


class LambdaFunctionUtilizationMetric(SdkBaseModel):
    name: Optional[NameLambdaFunctionUtilizationMetricOrStr] = UNSET
    """The name of the utilization metric. The following utilization metrics are available: Duration - The amount of
    time that your function code spends processing an event. Memory - The amount of memory used per invocation."""

    statistic: Optional[StatisticOrStr] = UNSET
    """The statistic of the utilization metric. The Compute Optimizer API, Command Line Interface (CLI), and SDKs return
    utilization metrics using only the Maximum statistic, which is the highest value observed during the specified
    period. The Compute Optimizer console displays graphs for some utilization metrics using the Average statistic,
    which is the value of Sum / SampleCount during the specified period. For more information, see Viewing resource
    recommendations in the Compute Optimizer User Guide. You can also get averaged utilization metric data for your
    resources using Amazon CloudWatch. For"""

    value: Optional[float] = UNSET
    """The value of the utilization metric."""


class LambdaFunctionUtilizationMetricDict(TypedDict):
    name: NotRequired[NameLambdaFunctionUtilizationMetricOrStr]
    statistic: NotRequired[StatisticOrStr]
    value: NotRequired[float]
