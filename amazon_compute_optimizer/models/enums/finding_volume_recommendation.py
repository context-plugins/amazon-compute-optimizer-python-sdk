from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class FindingVolumeRecommendation(str, Enum):
    """The finding classification of the volume. Findings for volumes include: NotOptimized —A volume is considered not
    optimized when Compute Optimizer identifies a recommendation that can provide better performance for your workload.
    Optimized —An volume is considered optimized when Compute Optimizer determines that the volume is correctly
    provisioned to run your workload based on the chosen volume type. For optimized resources, Compute Optimizer might
    recommend a new generation volume type."""

    OPTIMIZED = "Optimized"
    NOT_OPTIMIZED = "NotOptimized"

    __str__ = str.__str__


FindingVolumeRecommendationOrStr: TypeAlias = Annotated[
    FindingVolumeRecommendation | str, open_enum_validator(FindingVolumeRecommendation)
]
