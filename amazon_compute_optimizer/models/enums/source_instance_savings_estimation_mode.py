from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SourceInstanceSavingsEstimationMode(str, Enum):
    """Describes the source for calculating the savings opportunity for Amazon EC2 instances."""

    PUBLIC_PRICING = "PublicPricing"
    COST_EXPLORER_RIGHTSIZING = "CostExplorerRightsizing"
    COST_OPTIMIZATION_HUB = "CostOptimizationHub"

    __str__ = str.__str__


SourceInstanceSavingsEstimationModeOrStr: TypeAlias = Annotated[
    SourceInstanceSavingsEstimationMode | str, open_enum_validator(SourceInstanceSavingsEstimationMode)
]
