from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .instance_estimated_monthly_savings import InstanceEstimatedMonthlySavings, InstanceEstimatedMonthlySavingsDict


class InstanceSavingsOpportunityAfterDiscounts(SdkBaseModel):
    savings_opportunity_percentage: Optional[float] = Field(default=UNSET, alias="savingsOpportunityPercentage")
    """The estimated monthly savings possible as a percentage of monthly cost after applying the Savings Plans and
    Reserved Instances discounts. This saving can be achieved by adopting Compute Optimizer’s EC2 instance
    recommendations."""

    estimated_monthly_savings: Optional[InstanceEstimatedMonthlySavings] = Field(
        default=UNSET, alias="estimatedMonthlySavings"
    )


class InstanceSavingsOpportunityAfterDiscountsDict(TypedDict):
    savings_opportunity_percentage: NotRequired[float]
    estimated_monthly_savings: NotRequired[InstanceEstimatedMonthlySavingsDict]
