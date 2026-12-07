from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .rds_database_projected_metric import RdsDatabaseProjectedMetric, RdsDatabaseProjectedMetricDict


class RdsDatabaseRecommendedOptionProjectedMetric(SdkBaseModel):
    recommended_db_instance_class: Optional[str] = Field(default=UNSET, alias="recommendedDBInstanceClass")
    """The recommended DB instance class for the Amazon Aurora or RDS database."""

    rank: Optional[int] = UNSET
    """The rank identifier of the Amazon Aurora or RDS DB instance recommendation option."""

    projected_metrics: Optional[list[RdsDatabaseProjectedMetric]] = Field(default=UNSET, alias="projectedMetrics")
    """An array of objects that describe the projected metric."""


class RdsDatabaseRecommendedOptionProjectedMetricDict(TypedDict):
    recommended_db_instance_class: NotRequired[str]
    rank: NotRequired[int]
    projected_metrics: NotRequired[list[RdsDatabaseProjectedMetricDict]]
