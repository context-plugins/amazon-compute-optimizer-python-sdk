from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.name_ecs_service_projected_metric import NameEcsServiceProjectedMetricOrStr


class EcsServiceProjectedMetric(SdkBaseModel):
    name: Optional[NameEcsServiceProjectedMetricOrStr] = UNSET
    """The name of the projected metric. The following metrics are available: Cpu — The percentage of allocated compute
    units that are currently in use on the service tasks. Memory — The percentage of memory that's currently in use on
    the service tasks."""

    timestamps: Optional[list[RFC3339DateTime]] = UNSET
    """The timestamps of the projected metric."""

    upper_bound_values: Optional[list[float]] = Field(default=UNSET, alias="upperBoundValues")
    """The upper bound values for the projected metric."""

    lower_bound_values: Optional[list[float]] = Field(default=UNSET, alias="lowerBoundValues")
    """The lower bound values for the projected metric."""


class EcsServiceProjectedMetricDict(TypedDict):
    name: NotRequired[NameEcsServiceProjectedMetricOrStr]
    timestamps: NotRequired[list[RFC3339DateTime]]
    upper_bound_values: NotRequired[list[float]]
    lower_bound_values: NotRequired[list[float]]
