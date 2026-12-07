from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SourceEbsSavingsEstimationMode(str, Enum):
    """Describes the source for calculating the savings opportunity for Amazon EBS volumes."""

    PUBLIC_PRICING = "PublicPricing"
    COST_EXPLORER_RIGHTSIZING = "CostExplorerRightsizing"
    COST_OPTIMIZATION_HUB = "CostOptimizationHub"

    __str__ = str.__str__


SourceEbsSavingsEstimationModeOrStr: TypeAlias = Annotated[
    SourceEbsSavingsEstimationMode | str, open_enum_validator(SourceEbsSavingsEstimationMode)
]
