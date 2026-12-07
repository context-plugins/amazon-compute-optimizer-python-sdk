from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .recommended_action_filter import RecommendedActionFilter, RecommendedActionFilterDict


class ListRecommendedActionSummariesRequest(SdkBaseModel):
    filters: Optional[list[RecommendedActionFilter]] = UNSET
    """A list of filters to apply when retrieving recommended action summaries. Filters can be based on resource type,
    action type, account ID, and other criteria."""

    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """The maximum number of recommended action summaries to return in a single response. Valid range is 1-1000."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """A token used for pagination to retrieve the next set of results when the response is truncated."""


class ListRecommendedActionSummariesRequestDict(TypedDict):
    filters: NotRequired[list[RecommendedActionFilterDict]]
    max_results: NotRequired[int]
    next_token: NotRequired[str]
