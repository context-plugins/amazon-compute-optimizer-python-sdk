from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .rds_instance_estimated_monthly_savings import (
    RdsInstanceEstimatedMonthlySavings,
    RdsInstanceEstimatedMonthlySavingsDict,
)


class RdsInstanceSavingsOpportunityAfterDiscounts(SdkBaseModel):
    savings_opportunity_percentage: Optional[float] = Field(default=UNSET, alias="savingsOpportunityPercentage")
    """The estimated monthly savings possible as a percentage of monthly cost by adopting Compute Optimizer’s DB
    instance recommendations. This includes any applicable Savings Plans discounts."""

    estimated_monthly_savings: Optional[RdsInstanceEstimatedMonthlySavings] = Field(
        default=UNSET, alias="estimatedMonthlySavings"
    )


class RdsInstanceSavingsOpportunityAfterDiscountsDict(TypedDict):
    savings_opportunity_percentage: NotRequired[float]
    estimated_monthly_savings: NotRequired[RdsInstanceEstimatedMonthlySavingsDict]
