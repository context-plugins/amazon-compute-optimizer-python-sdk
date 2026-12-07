from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class NameEcsServiceUtilizationMetric(str, Enum):
    """The name of the utilization metric. The following utilization metrics are available: Cpu — The amount of CPU
    capacity that's used in the service. Memory — The amount of memory that's used in the service."""

    CPU = "Cpu"
    MEMORY = "Memory"

    __str__ = str.__str__


NameEcsServiceUtilizationMetricOrStr: TypeAlias = Annotated[
    NameEcsServiceUtilizationMetric | str, open_enum_validator(NameEcsServiceUtilizationMetric)
]
