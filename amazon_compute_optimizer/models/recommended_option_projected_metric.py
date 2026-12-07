from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .projected_metric import ProjectedMetric, ProjectedMetricDict


class RecommendedOptionProjectedMetric(SdkBaseModel):
    recommended_instance_type: Optional[str] = Field(default=UNSET, alias="recommendedInstanceType")
    """The recommended instance type."""

    rank: Optional[int] = UNSET
    """The rank of the recommendation option projected metric. The top recommendation option is ranked as 1. The
    projected metric rank correlates to the recommendation option rank. For example, the projected metric ranked as 1 is
    related to the recommendation option that is also ranked as 1 in the same response."""

    projected_metrics: Optional[list[ProjectedMetric]] = Field(default=UNSET, alias="projectedMetrics")
    """An array of objects that describe a projected utilization metric."""


class RecommendedOptionProjectedMetricDict(TypedDict):
    recommended_instance_type: NotRequired[str]
    rank: NotRequired[int]
    projected_metrics: NotRequired[list[ProjectedMetricDict]]
