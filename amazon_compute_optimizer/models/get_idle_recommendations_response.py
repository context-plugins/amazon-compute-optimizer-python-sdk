from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .idle_recommendation import IdleRecommendation, IdleRecommendationDict
from .idle_recommendation_error import IdleRecommendationError, IdleRecommendationErrorDict


class GetIdleRecommendationsResponse(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The token to advance to the next page of idle resource recommendations."""

    idle_recommendations: Optional[list[IdleRecommendation]] = Field(default=UNSET, alias="idleRecommendations")
    """An array of objects that describe the idle resource recommendations."""

    errors: Optional[list[IdleRecommendationError]] = UNSET
    """An array of objects that describe errors of the request."""


class GetIdleRecommendationsResponseDict(TypedDict):
    next_token: NotRequired[str]
    idle_recommendations: NotRequired[list[IdleRecommendationDict]]
    errors: NotRequired[list[IdleRecommendationErrorDict]]
