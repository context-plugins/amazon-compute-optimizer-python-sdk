from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .recommendation_preferences_detail import RecommendationPreferencesDetail, RecommendationPreferencesDetailDict


class GetRecommendationPreferencesResponse(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The token to use to advance to the next page of recommendation preferences. This value is null when there are no
    more pages of recommendation preferences to return."""

    recommendation_preferences_details: Optional[list[RecommendationPreferencesDetail]] = Field(
        default=UNSET, alias="recommendationPreferencesDetails"
    )
    """An array of objects that describe recommendation preferences."""


class GetRecommendationPreferencesResponseDict(TypedDict):
    next_token: NotRequired[str]
    recommendation_preferences_details: NotRequired[list[RecommendationPreferencesDetailDict]]
