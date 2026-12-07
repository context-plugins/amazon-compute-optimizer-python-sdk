from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .lambda_estimated_monthly_savings import LambdaEstimatedMonthlySavings, LambdaEstimatedMonthlySavingsDict


class LambdaSavingsOpportunityAfterDiscounts(SdkBaseModel):
    savings_opportunity_percentage: Optional[float] = Field(default=UNSET, alias="savingsOpportunityPercentage")
    """The estimated monthly savings possible as a percentage of monthly cost by adopting Compute Optimizer’s Lambda
    function recommendations. This includes any applicable Savings Plans discounts."""

    estimated_monthly_savings: Optional[LambdaEstimatedMonthlySavings] = Field(
        default=UNSET, alias="estimatedMonthlySavings"
    )


class LambdaSavingsOpportunityAfterDiscountsDict(TypedDict):
    savings_opportunity_percentage: NotRequired[float]
    estimated_monthly_savings: NotRequired[LambdaEstimatedMonthlySavingsDict]
