from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class NameLambdaFunctionUtilizationMetric(str, Enum):
    """The name of the utilization metric. The following utilization metrics are available: Duration - The amount of
    time that your function code spends processing an event. Memory - The amount of memory used per invocation."""

    DURATION = "Duration"
    MEMORY = "Memory"

    __str__ = str.__str__


NameLambdaFunctionUtilizationMetricOrStr: TypeAlias = Annotated[
    NameLambdaFunctionUtilizationMetric | str, open_enum_validator(NameLambdaFunctionUtilizationMetric)
]
