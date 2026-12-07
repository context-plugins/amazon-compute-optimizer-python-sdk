from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .rds_database_recommended_option_projected_metric import (
    RdsDatabaseRecommendedOptionProjectedMetric,
    RdsDatabaseRecommendedOptionProjectedMetricDict,
)


class GetRdsDatabaseRecommendationProjectedMetricsResponse(SdkBaseModel):
    recommended_option_projected_metrics: Optional[list[RdsDatabaseRecommendedOptionProjectedMetric]] = Field(
        default=UNSET, alias="recommendedOptionProjectedMetrics"
    )
    """An array of objects that describes the projected metrics."""


class GetRdsDatabaseRecommendationProjectedMetricsResponseDict(TypedDict):
    recommended_option_projected_metrics: NotRequired[list[RdsDatabaseRecommendedOptionProjectedMetricDict]]
