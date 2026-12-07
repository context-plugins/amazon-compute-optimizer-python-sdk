from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .get_recommendation_error import GetRecommendationError, GetRecommendationErrorDict
from .rdsdb_recommendation import RdsdbRecommendation, RdsdbRecommendationDict


class GetRdsDatabaseRecommendationsResponse(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The token to advance to the next page of Amazon Aurora and RDS database recommendations."""

    rds_db_recommendations: Optional[list[RdsdbRecommendation]] = Field(default=UNSET, alias="rdsDBRecommendations")
    """An array of objects that describe the Amazon Aurora and RDS database recommendations."""

    errors: Optional[list[GetRecommendationError]] = UNSET
    """An array of objects that describe errors of the request."""


class GetRdsDatabaseRecommendationsResponseDict(TypedDict):
    next_token: NotRequired[str]
    rds_db_recommendations: NotRequired[list[RdsdbRecommendationDict]]
    errors: NotRequired[list[GetRecommendationErrorDict]]
