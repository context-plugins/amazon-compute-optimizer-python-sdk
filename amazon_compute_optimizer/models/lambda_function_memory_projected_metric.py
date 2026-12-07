from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.name_lambda_function_memory_projected_metric import NameLambdaFunctionMemoryProjectedMetricOrStr
from .enums.statistic_lambda_function_memory_projected_metric import StatisticLambdaFunctionMemoryProjectedMetricOrStr


class LambdaFunctionMemoryProjectedMetric(SdkBaseModel):
    name: Optional[NameLambdaFunctionMemoryProjectedMetricOrStr] = UNSET
    """The name of the projected utilization metric."""

    statistic: Optional[StatisticLambdaFunctionMemoryProjectedMetricOrStr] = UNSET
    """The statistic of the projected utilization metric."""

    value: Optional[float] = UNSET
    """The values of the projected utilization metrics."""


class LambdaFunctionMemoryProjectedMetricDict(TypedDict):
    name: NotRequired[NameLambdaFunctionMemoryProjectedMetricOrStr]
    statistic: NotRequired[StatisticLambdaFunctionMemoryProjectedMetricOrStr]
    value: NotRequired[float]
