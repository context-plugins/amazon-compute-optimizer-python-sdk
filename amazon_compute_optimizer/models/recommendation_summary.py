from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .current_performance_risk_ratings import CurrentPerformanceRiskRatings, CurrentPerformanceRiskRatingsDict
from .enums.recommendation_resource_type import RecommendationResourceTypeOrStr
from .idle_summary import IdleSummary, IdleSummaryDict
from .inferred_workload_saving import InferredWorkloadSaving, InferredWorkloadSavingDict
from .savings_opportunity import SavingsOpportunity, SavingsOpportunityDict
from .summary import Summary, SummaryDict


class RecommendationSummary(SdkBaseModel):
    summaries: Optional[list[Summary]] = UNSET
    """An array of objects that describe a recommendation summary."""

    idle_summaries: Optional[list[IdleSummary]] = Field(default=UNSET, alias="idleSummaries")
    """Describes the findings summary of the idle resources."""

    recommendation_resource_type: Optional[RecommendationResourceTypeOrStr] = Field(
        default=UNSET, alias="recommendationResourceType"
    )
    """The resource type that the recommendation summary applies to."""

    account_id: Optional[str] = Field(default=UNSET, alias="accountId")
    """The Amazon Web Services account ID of the recommendation summary."""

    savings_opportunity: Optional[SavingsOpportunity] = Field(default=UNSET, alias="savingsOpportunity")
    idle_savings_opportunity: Optional[SavingsOpportunity] = Field(default=UNSET, alias="idleSavingsOpportunity")
    aggregated_savings_opportunity: Optional[SavingsOpportunity] = Field(
        default=UNSET, alias="aggregatedSavingsOpportunity"
    )
    current_performance_risk_ratings: Optional[CurrentPerformanceRiskRatings] = Field(
        default=UNSET, alias="currentPerformanceRiskRatings"
    )
    inferred_workload_savings: Optional[list[InferredWorkloadSaving]] = Field(
        default=UNSET, alias="inferredWorkloadSavings"
    )
    """An array of objects that describes the estimated monthly saving amounts for the instances running on the
    specified inferredWorkloadTypes. The array contains the top five savings opportunites for the instances that run
    inferred workload types."""


class RecommendationSummaryDict(TypedDict):
    summaries: NotRequired[list[SummaryDict]]
    idle_summaries: NotRequired[list[IdleSummaryDict]]
    recommendation_resource_type: NotRequired[RecommendationResourceTypeOrStr]
    account_id: NotRequired[str]
    savings_opportunity: NotRequired[SavingsOpportunityDict]
    idle_savings_opportunity: NotRequired[SavingsOpportunityDict]
    aggregated_savings_opportunity: NotRequired[SavingsOpportunityDict]
    current_performance_risk_ratings: NotRequired[CurrentPerformanceRiskRatingsDict]
    inferred_workload_savings: NotRequired[list[InferredWorkloadSavingDict]]
