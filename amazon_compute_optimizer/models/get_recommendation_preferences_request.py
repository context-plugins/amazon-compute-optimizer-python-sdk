from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.resource_type_get_recommendation_preferences_request import (
    ResourceTypeGetRecommendationPreferencesRequestOrStr,
)
from .scope import Scope, ScopeDict


class GetRecommendationPreferencesRequest(SdkBaseModel):
    resource_type: ResourceTypeGetRecommendationPreferencesRequestOrStr = Field(alias="resourceType")
    """The target resource type of the recommendation preference for which to return preferences. The Ec2Instance option
    encompasses standalone instances and instances that are part of Auto Scaling groups. The AutoScalingGroup option
    encompasses only instances that are part of an Auto Scaling group."""

    scope: Optional[Scope] = UNSET
    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The token to advance to the next page of recommendation preferences."""

    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """The maximum number of recommendation preferences to return with a single request. To retrieve the remaining
    results, make another request with the returned nextToken value."""


class GetRecommendationPreferencesRequestDict(TypedDict):
    resource_type: ResourceTypeGetRecommendationPreferencesRequestOrStr
    scope: NotRequired[ScopeDict]
    next_token: NotRequired[str]
    max_results: NotRequired[int]
