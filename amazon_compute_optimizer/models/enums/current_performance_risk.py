from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class CurrentPerformanceRisk(str, Enum):
    """The risk of the current Auto Scaling group not meeting the performance needs of its workloads. The higher the
    risk, the more likely the current Auto Scaling group configuration has insufficient capacity and cannot meet
    workload requirements."""

    VERY_LOW = "VeryLow"
    LOW = "Low"
    MEDIUM = "Medium"
    HIGH = "High"

    __str__ = str.__str__


CurrentPerformanceRiskOrStr: TypeAlias = Annotated[
    CurrentPerformanceRisk | str, open_enum_validator(CurrentPerformanceRisk)
]
