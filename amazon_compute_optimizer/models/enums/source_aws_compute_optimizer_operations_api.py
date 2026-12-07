from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SourceAwsComputeOptimizerOperationsApi(str, Enum):
    """Describes the source for calculating the savings opportunity for DB instances."""

    PUBLIC_PRICING = "PublicPricing"
    COST_EXPLORER_RIGHTSIZING = "CostExplorerRightsizing"
    COST_OPTIMIZATION_HUB = "CostOptimizationHub"

    __str__ = str.__str__


SourceAwsComputeOptimizerOperationsApiOrStr: TypeAlias = Annotated[
    SourceAwsComputeOptimizerOperationsApi | str, open_enum_validator(SourceAwsComputeOptimizerOperationsApi)
]
