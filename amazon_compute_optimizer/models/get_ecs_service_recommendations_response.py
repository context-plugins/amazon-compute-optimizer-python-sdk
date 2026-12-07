from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .ecs_service_recommendation import EcsServiceRecommendation, EcsServiceRecommendationDict
from .get_recommendation_error import GetRecommendationError, GetRecommendationErrorDict


class GetEcsServiceRecommendationsResponse(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The token to advance to the next page of Amazon ECS service recommendations."""

    ecs_service_recommendations: Optional[list[EcsServiceRecommendation]] = Field(
        default=UNSET, alias="ecsServiceRecommendations"
    )
    """An array of objects that describe the Amazon ECS service recommendations."""

    errors: Optional[list[GetRecommendationError]] = UNSET
    """An array of objects that describe errors of the request."""


class GetEcsServiceRecommendationsResponseDict(TypedDict):
    next_token: NotRequired[str]
    ecs_service_recommendations: NotRequired[list[EcsServiceRecommendationDict]]
    errors: NotRequired[list[GetRecommendationErrorDict]]
