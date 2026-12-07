from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .estimated_monthly_savings import EstimatedMonthlySavings, EstimatedMonthlySavingsDict


class SavingsOpportunity(SdkBaseModel):
    savings_opportunity_percentage: Optional[float] = Field(default=UNSET, alias="savingsOpportunityPercentage")
    """The estimated monthly savings possible as a percentage of monthly cost by adopting Compute Optimizer
    recommendations for a given resource."""

    estimated_monthly_savings: Optional[EstimatedMonthlySavings] = Field(default=UNSET, alias="estimatedMonthlySavings")


class SavingsOpportunityDict(TypedDict):
    savings_opportunity_percentage: NotRequired[float]
    estimated_monthly_savings: NotRequired[EstimatedMonthlySavingsDict]
