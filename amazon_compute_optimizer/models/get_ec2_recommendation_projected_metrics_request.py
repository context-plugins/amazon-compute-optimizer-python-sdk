from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.stat import StatOrStr
from .recommendation_preferences import RecommendationPreferences, RecommendationPreferencesDict


class GetEc2RecommendationProjectedMetricsRequest(SdkBaseModel):
    instance_arn: str = Field(alias="instanceArn")
    """The Amazon Resource Name (ARN) of the instances for which to return recommendation projected metrics."""

    stat: StatOrStr
    """The statistic of the projected metrics."""

    period: int
    """The granularity, in seconds, of the projected metrics data points."""

    start_time: RFC3339DateTime = Field(alias="startTime")
    """The timestamp of the first projected metrics data point to return."""

    end_time: RFC3339DateTime = Field(alias="endTime")
    """The timestamp of the last projected metrics data point to return."""

    recommendation_preferences: Optional[RecommendationPreferences] = Field(
        default=UNSET, alias="recommendationPreferences"
    )


class GetEc2RecommendationProjectedMetricsRequestDict(TypedDict):
    instance_arn: str
    stat: StatOrStr
    period: int
    start_time: RFC3339DateTime
    end_time: RFC3339DateTime
    recommendation_preferences: NotRequired[RecommendationPreferencesDict]
