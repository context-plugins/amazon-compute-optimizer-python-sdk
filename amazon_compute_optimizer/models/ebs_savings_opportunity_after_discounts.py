from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .ebs_estimated_monthly_savings import EbsEstimatedMonthlySavings, EbsEstimatedMonthlySavingsDict


class EbsSavingsOpportunityAfterDiscounts(SdkBaseModel):
    savings_opportunity_percentage: Optional[float] = Field(default=UNSET, alias="savingsOpportunityPercentage")
    """The estimated monthly savings possible as a percentage of monthly cost after applying the specific discounts.
    This saving can be achieved by adopting Compute Optimizer’s Amazon EBS volume recommendations."""

    estimated_monthly_savings: Optional[EbsEstimatedMonthlySavings] = Field(
        default=UNSET, alias="estimatedMonthlySavings"
    )


class EbsSavingsOpportunityAfterDiscountsDict(TypedDict):
    savings_opportunity_percentage: NotRequired[float]
    estimated_monthly_savings: NotRequired[EbsEstimatedMonthlySavingsDict]
