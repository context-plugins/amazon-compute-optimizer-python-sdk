from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .ecs_service_recommendation_filter import EcsServiceRecommendationFilter, EcsServiceRecommendationFilterDict


class GetEcsServiceRecommendationsRequest(SdkBaseModel):
    service_arns: Optional[list[str]] = Field(default=UNSET, alias="serviceArns")
    """The ARN that identifies the Amazon ECS service. The following is the format of the ARN:
    arn:aws:ecs:region:aws_account_id:service/cluster-name/service-name"""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The token to advance to the next page of Amazon ECS service recommendations."""

    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """The maximum number of Amazon ECS service recommendations to return with a single request. To retrieve the
    remaining results, make another request with the returned nextToken value."""

    filters: Optional[list[EcsServiceRecommendationFilter]] = UNSET
    """An array of objects to specify a filter that returns a more specific list of Amazon ECS service
    recommendations."""

    account_ids: Optional[list[str]] = Field(default=UNSET, alias="accountIds")
    """Return the Amazon ECS service recommendations to the specified Amazon Web Services account IDs. If your account
    is the management account or the delegated administrator of an organization, use this parameter to return the Amazon
    ECS service recommendations to specific member accounts. You can only specify one account ID per request."""


class GetEcsServiceRecommendationsRequestDict(TypedDict):
    service_arns: NotRequired[list[str]]
    next_token: NotRequired[str]
    max_results: NotRequired[int]
    filters: NotRequired[list[EcsServiceRecommendationFilterDict]]
    account_ids: NotRequired[list[str]]
