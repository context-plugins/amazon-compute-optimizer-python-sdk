from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.recommendation_source_type import RecommendationSourceTypeOrStr


class RecommendationSource(SdkBaseModel):
    recommendation_source_arn: Optional[str] = Field(default=UNSET, alias="recommendationSourceArn")
    """The Amazon Resource Name (ARN) of the recommendation source."""

    recommendation_source_type: Optional[RecommendationSourceTypeOrStr] = Field(
        default=UNSET, alias="recommendationSourceType"
    )
    """The resource type of the recommendation source."""


class RecommendationSourceDict(TypedDict):
    recommendation_source_arn: NotRequired[str]
    recommendation_source_type: NotRequired[RecommendationSourceTypeOrStr]
