from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .recommendation_summary import RecommendationSummary, RecommendationSummaryDict


class GetRecommendationSummariesResponse(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The token to use to advance to the next page of recommendation summaries. This value is null when there are no
    more pages of recommendation summaries to return."""

    recommendation_summaries: Optional[list[RecommendationSummary]] = Field(
        default=UNSET, alias="recommendationSummaries"
    )
    """An array of objects that summarize a recommendation."""


class GetRecommendationSummariesResponseDict(TypedDict):
    next_token: NotRequired[str]
    recommendation_summaries: NotRequired[list[RecommendationSummaryDict]]
