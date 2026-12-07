from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .ecs_service_projected_metric import EcsServiceProjectedMetric, EcsServiceProjectedMetricDict


class EcsServiceRecommendedOptionProjectedMetric(SdkBaseModel):
    recommended_cpu_units: Optional[int] = Field(default=UNSET, alias="recommendedCpuUnits")
    """The recommended CPU size for the Amazon ECS service."""

    recommended_memory_size: Optional[int] = Field(default=UNSET, alias="recommendedMemorySize")
    """The recommended memory size for the Amazon ECS service."""

    projected_metrics: Optional[list[EcsServiceProjectedMetric]] = Field(default=UNSET, alias="projectedMetrics")
    """An array of objects that describe the projected metric."""


class EcsServiceRecommendedOptionProjectedMetricDict(TypedDict):
    recommended_cpu_units: NotRequired[int]
    recommended_memory_size: NotRequired[int]
    projected_metrics: NotRequired[list[EcsServiceProjectedMetricDict]]
