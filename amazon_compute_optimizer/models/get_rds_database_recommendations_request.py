from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .rdsdb_recommendation_filter import RdsdbRecommendationFilter, RdsdbRecommendationFilterDict
from .recommendation_preferences import RecommendationPreferences, RecommendationPreferencesDict


class GetRdsDatabaseRecommendationsRequest(SdkBaseModel):
    resource_arns: Optional[list[str]] = Field(default=UNSET, alias="resourceArns")
    """The ARN that identifies the Amazon Aurora or RDS database. The following is the format of the ARN:
    arn:aws:rds:{region}:{accountId}:db:{resourceName} The following is the format of a DB Cluster ARN:
    arn:aws:rds:{region}:{accountId}:cluster:{resourceName}"""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The token to advance to the next page of Amazon Aurora and RDS database recommendations."""

    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """The maximum number of Amazon Aurora and RDS database recommendations to return with a single request. To retrieve
    the remaining results, make another request with the returned nextToken value."""

    filters: Optional[list[RdsdbRecommendationFilter]] = UNSET
    """An array of objects to specify a filter that returns a more specific list of Amazon Aurora and RDS database
    recommendations."""

    account_ids: Optional[list[str]] = Field(default=UNSET, alias="accountIds")
    """Return the Amazon Aurora and RDS database recommendations to the specified Amazon Web Services account IDs. If
    your account is the management account or the delegated administrator of an organization, use this parameter to
    return the Amazon Aurora and RDS database recommendations to specific member accounts. You can only specify one
    account ID per request."""

    recommendation_preferences: Optional[RecommendationPreferences] = Field(
        default=UNSET, alias="recommendationPreferences"
    )


class GetRdsDatabaseRecommendationsRequestDict(TypedDict):
    resource_arns: NotRequired[list[str]]
    next_token: NotRequired[str]
    max_results: NotRequired[int]
    filters: NotRequired[list[RdsdbRecommendationFilterDict]]
    account_ids: NotRequired[list[str]]
    recommendation_preferences: NotRequired[RecommendationPreferencesDict]
