from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .auto_scaling_group_recommendation import AutoScalingGroupRecommendation, AutoScalingGroupRecommendationDict
from .get_recommendation_error import GetRecommendationError, GetRecommendationErrorDict


class GetAutoScalingGroupRecommendationsResponse(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The token to use to advance to the next page of Auto Scaling group recommendations. This value is null when there
    are no more pages of Auto Scaling group recommendations to return."""

    auto_scaling_group_recommendations: Optional[list[AutoScalingGroupRecommendation]] = Field(
        default=UNSET, alias="autoScalingGroupRecommendations"
    )
    """An array of objects that describe Auto Scaling group recommendations."""

    errors: Optional[list[GetRecommendationError]] = UNSET
    """An array of objects that describe errors of the request. For example, an error is returned if you request
    recommendations for an unsupported Auto Scaling group."""


class GetAutoScalingGroupRecommendationsResponseDict(TypedDict):
    next_token: NotRequired[str]
    auto_scaling_group_recommendations: NotRequired[list[AutoScalingGroupRecommendationDict]]
    errors: NotRequired[list[GetRecommendationErrorDict]]
