from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .lambda_function_memory_projected_metric import (
    LambdaFunctionMemoryProjectedMetric,
    LambdaFunctionMemoryProjectedMetricDict,
)
from .lambda_savings_opportunity_after_discounts import (
    LambdaSavingsOpportunityAfterDiscounts,
    LambdaSavingsOpportunityAfterDiscountsDict,
)
from .savings_opportunity import SavingsOpportunity, SavingsOpportunityDict


class LambdaFunctionMemoryRecommendationOption(SdkBaseModel):
    rank: Optional[int] = UNSET
    """The rank of the function recommendation option. The top recommendation option is ranked as 1."""

    memory_size: Optional[int] = Field(default=UNSET, alias="memorySize")
    """The memory size, in MB, of the function recommendation option."""

    projected_utilization_metrics: Optional[list[LambdaFunctionMemoryProjectedMetric]] = Field(
        default=UNSET, alias="projectedUtilizationMetrics"
    )
    """An array of objects that describe the projected utilization metrics of the function recommendation option."""

    savings_opportunity: Optional[SavingsOpportunity] = Field(default=UNSET, alias="savingsOpportunity")
    savings_opportunity_after_discounts: Optional[LambdaSavingsOpportunityAfterDiscounts] = Field(
        default=UNSET, alias="savingsOpportunityAfterDiscounts"
    )


class LambdaFunctionMemoryRecommendationOptionDict(TypedDict):
    rank: NotRequired[int]
    memory_size: NotRequired[int]
    projected_utilization_metrics: NotRequired[list[LambdaFunctionMemoryProjectedMetricDict]]
    savings_opportunity: NotRequired[SavingsOpportunityDict]
    savings_opportunity_after_discounts: NotRequired[LambdaSavingsOpportunityAfterDiscountsDict]
