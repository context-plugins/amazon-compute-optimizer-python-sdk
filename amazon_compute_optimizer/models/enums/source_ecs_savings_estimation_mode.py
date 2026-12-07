from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SourceEcsSavingsEstimationMode(str, Enum):
    """Describes the source for calculating the savings opportunity for Amazon ECS services."""

    PUBLIC_PRICING = "PublicPricing"
    COST_EXPLORER_RIGHTSIZING = "CostExplorerRightsizing"
    COST_OPTIMIZATION_HUB = "CostOptimizationHub"

    __str__ = str.__str__


SourceEcsSavingsEstimationModeOrStr: TypeAlias = Annotated[
    SourceEcsSavingsEstimationMode | str, open_enum_validator(SourceEcsSavingsEstimationMode)
]
