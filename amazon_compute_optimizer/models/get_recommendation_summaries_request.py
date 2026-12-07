from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GetRecommendationSummariesRequest(SdkBaseModel):
    account_ids: Optional[list[str]] = Field(default=UNSET, alias="accountIds")
    """The ID of the Amazon Web Services account for which to return recommendation summaries. If your account is the
    management account of an organization, use this parameter to specify the member account for which you want to return
    recommendation summaries. Only one account ID can be specified per request."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The token to advance to the next page of recommendation summaries."""

    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """The maximum number of recommendation summaries to return with a single request. To retrieve the remaining
    results, make another request with the returned nextToken value."""


class GetRecommendationSummariesRequestDict(TypedDict):
    account_ids: NotRequired[list[str]]
    next_token: NotRequired[str]
    max_results: NotRequired[int]
