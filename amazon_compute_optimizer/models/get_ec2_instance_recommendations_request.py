from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .filter import Filter, FilterDict
from .recommendation_preferences import RecommendationPreferences, RecommendationPreferencesDict


class GetEc2InstanceRecommendationsRequest(SdkBaseModel):
    instance_arns: Optional[list[str]] = Field(default=UNSET, alias="instanceArns")
    """The Amazon Resource Name (ARN) of the instances for which to return recommendations."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The token to advance to the next page of instance recommendations."""

    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """The maximum number of instance recommendations to return with a single request. To retrieve the remaining
    results, make another request with the returned nextToken value."""

    filters: Optional[list[Filter]] = UNSET
    """An array of objects to specify a filter that returns a more specific list of instance recommendations."""

    account_ids: Optional[list[str]] = Field(default=UNSET, alias="accountIds")
    """The ID of the Amazon Web Services account for which to return instance recommendations. If your account is the
    management account of an organization, use this parameter to specify the member account for which you want to return
    instance recommendations. Only one account ID can be specified per request."""

    recommendation_preferences: Optional[RecommendationPreferences] = Field(
        default=UNSET, alias="recommendationPreferences"
    )


class GetEc2InstanceRecommendationsRequestDict(TypedDict):
    instance_arns: NotRequired[list[str]]
    next_token: NotRequired[str]
    max_results: NotRequired[int]
    filters: NotRequired[list[FilterDict]]
    account_ids: NotRequired[list[str]]
    recommendation_preferences: NotRequired[RecommendationPreferencesDict]
