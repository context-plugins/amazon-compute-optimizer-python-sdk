from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .get_recommendation_error import GetRecommendationError, GetRecommendationErrorDict
from .instance_recommendation import InstanceRecommendation, InstanceRecommendationDict


class GetEc2InstanceRecommendationsResponse(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The token to use to advance to the next page of instance recommendations. This value is null when there are no
    more pages of instance recommendations to return."""

    instance_recommendations: Optional[list[InstanceRecommendation]] = Field(
        default=UNSET, alias="instanceRecommendations"
    )
    """An array of objects that describe instance recommendations."""

    errors: Optional[list[GetRecommendationError]] = UNSET
    """An array of objects that describe errors of the request. For example, an error is returned if you request
    recommendations for an instance of an unsupported instance family."""


class GetEc2InstanceRecommendationsResponseDict(TypedDict):
    next_token: NotRequired[str]
    instance_recommendations: NotRequired[list[InstanceRecommendationDict]]
    errors: NotRequired[list[GetRecommendationErrorDict]]
