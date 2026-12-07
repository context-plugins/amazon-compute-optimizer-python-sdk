from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .recommended_action_summary import RecommendedActionSummary, RecommendedActionSummaryDict


class ListRecommendedActionSummariesResponse(SdkBaseModel):
    recommended_action_summaries: Optional[list[RecommendedActionSummary]] = Field(
        default=UNSET, alias="recommendedActionSummaries"
    )
    """The summary of recommended actions that match the specified criteria."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """A token used for pagination. If present, indicates there are more results available and can be used in subsequent
    requests."""


class ListRecommendedActionSummariesResponseDict(TypedDict):
    recommended_action_summaries: NotRequired[list[RecommendedActionSummaryDict]]
    next_token: NotRequired[str]
