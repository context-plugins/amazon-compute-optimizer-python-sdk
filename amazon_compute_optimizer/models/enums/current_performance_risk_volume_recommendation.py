from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class CurrentPerformanceRiskVolumeRecommendation(str, Enum):
    """The risk of the current EBS volume not meeting the performance needs of its workloads. The higher the risk, the
    more likely the current EBS volume doesn't have sufficient capacity."""

    VERY_LOW = "VeryLow"
    LOW = "Low"
    MEDIUM = "Medium"
    HIGH = "High"

    __str__ = str.__str__


CurrentPerformanceRiskVolumeRecommendationOrStr: TypeAlias = Annotated[
    CurrentPerformanceRiskVolumeRecommendation | str, open_enum_validator(CurrentPerformanceRiskVolumeRecommendation)
]
