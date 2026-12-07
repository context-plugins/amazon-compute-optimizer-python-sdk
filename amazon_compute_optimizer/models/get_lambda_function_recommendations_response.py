from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .lambda_function_recommendation import LambdaFunctionRecommendation, LambdaFunctionRecommendationDict


class GetLambdaFunctionRecommendationsResponse(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The token to use to advance to the next page of function recommendations. This value is null when there are no
    more pages of function recommendations to return."""

    lambda_function_recommendations: Optional[list[LambdaFunctionRecommendation]] = Field(
        default=UNSET, alias="lambdaFunctionRecommendations"
    )
    """An array of objects that describe function recommendations."""


class GetLambdaFunctionRecommendationsResponseDict(TypedDict):
    next_token: NotRequired[str]
    lambda_function_recommendations: NotRequired[list[LambdaFunctionRecommendationDict]]
