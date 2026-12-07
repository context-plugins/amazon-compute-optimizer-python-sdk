from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .idle_recommendation_filter import IdleRecommendationFilter, IdleRecommendationFilterDict
from .order_by import OrderBy, OrderByDict


class GetIdleRecommendationsRequest(SdkBaseModel):
    resource_arns: Optional[list[str]] = Field(default=UNSET, alias="resourceArns")
    """The ARN that identifies the idle resource."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The token to advance to the next page of idle resource recommendations."""

    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """The maximum number of idle resource recommendations to return with a single request. To retrieve the remaining
    results, make another request with the returned nextToken value."""

    filters: Optional[list[IdleRecommendationFilter]] = UNSET
    """An array of objects to specify a filter that returns a more specific list of idle resource recommendations."""

    account_ids: Optional[list[str]] = Field(default=UNSET, alias="accountIds")
    """Return the idle resource recommendations to the specified Amazon Web Services account IDs. If your account is the
    management account or the delegated administrator of an organization, use this parameter to return the idle resource
    recommendations to specific member accounts. You can only specify one account ID per request."""

    order_by: Optional[OrderBy] = Field(default=UNSET, alias="orderBy")


class GetIdleRecommendationsRequestDict(TypedDict):
    resource_arns: NotRequired[list[str]]
    next_token: NotRequired[str]
    max_results: NotRequired[int]
    filters: NotRequired[list[IdleRecommendationFilterDict]]
    account_ids: NotRequired[list[str]]
    order_by: NotRequired[OrderByDict]
