from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.name_projected_metric import NameProjectedMetricOrStr


class ProjectedMetric(SdkBaseModel):
    name: Optional[NameProjectedMetricOrStr] = UNSET
    """The name of the projected utilization metric. The following projected utilization metrics are returned: Cpu - The
    projected percentage of allocated EC2 compute units that would be in use on the recommendation option had you used
    that resource during the analyzed period. This metric identifies the processing power required to run an application
    on the recommendation option. Depending on the instance type, tools in your operating system can show a lower
    percentage than CloudWatch when the instance is not allocated a full processor core. Memory - The percentage of
    memory that would be in use on t"""

    timestamps: Optional[list[RFC3339DateTime]] = UNSET
    """The timestamps of the projected utilization metric."""

    values: Optional[list[float]] = UNSET
    """The values of the projected utilization metrics."""


class ProjectedMetricDict(TypedDict):
    name: NotRequired[NameProjectedMetricOrStr]
    timestamps: NotRequired[list[RFC3339DateTime]]
    values: NotRequired[list[float]]
