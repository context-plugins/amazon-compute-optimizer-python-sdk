from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .ecs_estimated_monthly_savings import EcsEstimatedMonthlySavings, EcsEstimatedMonthlySavingsDict


class EcsSavingsOpportunityAfterDiscounts(SdkBaseModel):
    savings_opportunity_percentage: Optional[float] = Field(default=UNSET, alias="savingsOpportunityPercentage")
    """The estimated monthly savings possible as a percentage of monthly cost by adopting Compute Optimizer’s Amazon ECS
    service recommendations. This includes any applicable Savings Plans discounts."""

    estimated_monthly_savings: Optional[EcsEstimatedMonthlySavings] = Field(
        default=UNSET, alias="estimatedMonthlySavings"
    )


class EcsSavingsOpportunityAfterDiscountsDict(TypedDict):
    savings_opportunity_percentage: NotRequired[float]
    estimated_monthly_savings: NotRequired[EcsEstimatedMonthlySavingsDict]
