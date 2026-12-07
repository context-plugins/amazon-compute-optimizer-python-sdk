from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .recommended_action import RecommendedAction, RecommendedActionDict


class ListRecommendedActionsResponse(SdkBaseModel):
    recommended_actions: Optional[list[RecommendedAction]] = Field(default=UNSET, alias="recommendedActions")
    """The list of recommended actions that match the specified criteria."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """A token used for pagination. If present, indicates there are more results available and can be used in subsequent
    requests."""


class ListRecommendedActionsResponseDict(TypedDict):
    recommended_actions: NotRequired[list[RecommendedActionDict]]
    next_token: NotRequired[str]
