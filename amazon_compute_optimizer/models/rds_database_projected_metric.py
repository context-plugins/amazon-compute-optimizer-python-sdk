from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.name_rds_database_projected_metric import NameRdsDatabaseProjectedMetricOrStr


class RdsDatabaseProjectedMetric(SdkBaseModel):
    name: Optional[NameRdsDatabaseProjectedMetricOrStr] = UNSET
    """The name of the projected metric."""

    timestamps: Optional[list[RFC3339DateTime]] = UNSET
    """The timestamps of the projected metric."""

    values: Optional[list[float]] = UNSET
    """The values for the projected metric."""


class RdsDatabaseProjectedMetricDict(TypedDict):
    name: NotRequired[NameRdsDatabaseProjectedMetricOrStr]
    timestamps: NotRequired[list[RFC3339DateTime]]
    values: NotRequired[list[float]]
