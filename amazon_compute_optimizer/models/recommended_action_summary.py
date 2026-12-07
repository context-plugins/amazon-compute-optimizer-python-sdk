from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .recommended_action_total import RecommendedActionTotal, RecommendedActionTotalDict


class RecommendedActionSummary(SdkBaseModel):
    key: str
    """The grouping key used to categorize the recommended actions in this summary."""

    total: RecommendedActionTotal


class RecommendedActionSummaryDict(TypedDict):
    key: str
    total: RecommendedActionTotalDict
