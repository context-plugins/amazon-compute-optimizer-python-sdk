from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .get_recommendation_error import GetRecommendationError, GetRecommendationErrorDict
from .volume_recommendation import VolumeRecommendation, VolumeRecommendationDict


class GetEbsVolumeRecommendationsResponse(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The token to use to advance to the next page of volume recommendations. This value is null when there are no more
    pages of volume recommendations to return."""

    volume_recommendations: Optional[list[VolumeRecommendation]] = Field(default=UNSET, alias="volumeRecommendations")
    """An array of objects that describe volume recommendations."""

    errors: Optional[list[GetRecommendationError]] = UNSET
    """An array of objects that describe errors of the request. For example, an error is returned if you request
    recommendations for an unsupported volume."""


class GetEbsVolumeRecommendationsResponseDict(TypedDict):
    next_token: NotRequired[str]
    volume_recommendations: NotRequired[list[VolumeRecommendationDict]]
    errors: NotRequired[list[GetRecommendationErrorDict]]
