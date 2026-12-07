from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .idle_estimated_monthly_savings import IdleEstimatedMonthlySavings, IdleEstimatedMonthlySavingsDict


class IdleSavingsOpportunity(SdkBaseModel):
    savings_opportunity_percentage: Optional[float] = Field(default=UNSET, alias="savingsOpportunityPercentage")
    """The estimated monthly savings possible as a percentage of monthly cost by adopting Compute Optimizer's idle
    resource recommendations."""

    estimated_monthly_savings: Optional[IdleEstimatedMonthlySavings] = Field(
        default=UNSET, alias="estimatedMonthlySavings"
    )


class IdleSavingsOpportunityDict(TypedDict):
    savings_opportunity_percentage: NotRequired[float]
    estimated_monthly_savings: NotRequired[IdleEstimatedMonthlySavingsDict]
