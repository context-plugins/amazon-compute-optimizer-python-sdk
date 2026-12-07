from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SourceLambdaSavingsEstimationMode(str, Enum):
    """Describes the source for calculation of savings opportunity for Lambda functions."""

    PUBLIC_PRICING = "PublicPricing"
    COST_EXPLORER_RIGHTSIZING = "CostExplorerRightsizing"
    COST_OPTIMIZATION_HUB = "CostOptimizationHub"

    __str__ = str.__str__


SourceLambdaSavingsEstimationModeOrStr: TypeAlias = Annotated[
    SourceLambdaSavingsEstimationMode | str, open_enum_validator(SourceLambdaSavingsEstimationMode)
]
