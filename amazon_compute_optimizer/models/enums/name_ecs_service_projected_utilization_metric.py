from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class NameEcsServiceProjectedUtilizationMetric(str, Enum):
    """The name of the projected utilization metric. The following utilization metrics are available: Cpu — The
    percentage of allocated compute units that are currently in use on the service tasks. Memory — The percentage of
    memory that's currently in use on the service tasks."""

    CPU = "Cpu"
    MEMORY = "Memory"

    __str__ = str.__str__


NameEcsServiceProjectedUtilizationMetricOrStr: TypeAlias = Annotated[
    NameEcsServiceProjectedUtilizationMetric | str, open_enum_validator(NameEcsServiceProjectedUtilizationMetric)
]
