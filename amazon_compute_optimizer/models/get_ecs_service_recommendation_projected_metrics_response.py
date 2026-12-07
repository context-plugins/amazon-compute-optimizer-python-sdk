from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .ecs_service_recommended_option_projected_metric import (
    EcsServiceRecommendedOptionProjectedMetric,
    EcsServiceRecommendedOptionProjectedMetricDict,
)


class GetEcsServiceRecommendationProjectedMetricsResponse(SdkBaseModel):
    recommended_option_projected_metrics: Optional[list[EcsServiceRecommendedOptionProjectedMetric]] = Field(
        default=UNSET, alias="recommendedOptionProjectedMetrics"
    )
    """An array of objects that describes the projected metrics."""


class GetEcsServiceRecommendationProjectedMetricsResponseDict(TypedDict):
    recommended_option_projected_metrics: NotRequired[list[EcsServiceRecommendedOptionProjectedMetricDict]]
