from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatisticLambdaFunctionMemoryProjectedMetric(str, Enum):
    """The statistic of the projected utilization metric."""

    LOWER_BOUND = "LowerBound"
    UPPER_BOUND = "UpperBound"
    EXPECTED = "Expected"

    __str__ = str.__str__


StatisticLambdaFunctionMemoryProjectedMetricOrStr: TypeAlias = Annotated[
    StatisticLambdaFunctionMemoryProjectedMetric | str,
    open_enum_validator(StatisticLambdaFunctionMemoryProjectedMetric),
]
