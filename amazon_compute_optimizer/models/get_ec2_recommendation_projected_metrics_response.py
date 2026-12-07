from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .recommended_option_projected_metric import RecommendedOptionProjectedMetric, RecommendedOptionProjectedMetricDict


class GetEc2RecommendationProjectedMetricsResponse(SdkBaseModel):
    recommended_option_projected_metrics: Optional[list[RecommendedOptionProjectedMetric]] = Field(
        default=UNSET, alias="recommendedOptionProjectedMetrics"
    )
    """An array of objects that describes projected metrics."""


class GetEc2RecommendationProjectedMetricsResponseDict(TypedDict):
    recommended_option_projected_metrics: NotRequired[list[RecommendedOptionProjectedMetricDict]]
