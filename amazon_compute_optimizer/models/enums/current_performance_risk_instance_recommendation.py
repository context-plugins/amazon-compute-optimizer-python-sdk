from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class CurrentPerformanceRiskInstanceRecommendation(str, Enum):
    """The risk of the current instance not meeting the performance needs of its workloads. The higher the risk, the
    more likely the current instance cannot meet the performance requirements of its workload."""

    VERY_LOW = "VeryLow"
    LOW = "Low"
    MEDIUM = "Medium"
    HIGH = "High"

    __str__ = str.__str__


CurrentPerformanceRiskInstanceRecommendationOrStr: TypeAlias = Annotated[
    CurrentPerformanceRiskInstanceRecommendation | str,
    open_enum_validator(CurrentPerformanceRiskInstanceRecommendation),
]
