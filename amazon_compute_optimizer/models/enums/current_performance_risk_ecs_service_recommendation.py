from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class CurrentPerformanceRiskEcsServiceRecommendation(str, Enum):
    """The risk of the current Amazon ECS service not meeting the performance needs of its workloads. The higher the
    risk, the more likely the current service can't meet the performance requirements of its workload."""

    VERY_LOW = "VeryLow"
    LOW = "Low"
    MEDIUM = "Medium"
    HIGH = "High"

    __str__ = str.__str__


CurrentPerformanceRiskEcsServiceRecommendationOrStr: TypeAlias = Annotated[
    CurrentPerformanceRiskEcsServiceRecommendation | str,
    open_enum_validator(CurrentPerformanceRiskEcsServiceRecommendation),
]
