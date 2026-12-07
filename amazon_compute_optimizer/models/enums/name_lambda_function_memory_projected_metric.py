from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class NameLambdaFunctionMemoryProjectedMetric(str, Enum):
    """The name of the projected utilization metric."""

    DURATION = "Duration"

    __str__ = str.__str__


NameLambdaFunctionMemoryProjectedMetricOrStr: TypeAlias = Annotated[
    NameLambdaFunctionMemoryProjectedMetric | str, open_enum_validator(NameLambdaFunctionMemoryProjectedMetric)
]
