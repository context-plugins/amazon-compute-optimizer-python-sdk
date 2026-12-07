from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class MetricName(str, Enum):
    """The name of the resource utilization metric name to customize."""

    CPU_UTILIZATION = "CpuUtilization"
    MEMORY_UTILIZATION = "MemoryUtilization"

    __str__ = str.__str__


MetricNameOrStr: TypeAlias = Annotated[MetricName | str, open_enum_validator(MetricName)]
