from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetRdsDatabaseRecommendationProjectedMetrics(str, Enum):
    COMPUTE_OPTIMIZER_SERVICE_GET_RDS_DATABASE_RECOMMENDATION_PROJECTED_METRICS = "ComputeOptimizerService.GetRDSDatabaseRecommendationProjectedMetrics"

    __str__ = str.__str__


XAmzTargetGetRdsDatabaseRecommendationProjectedMetricsOrStr: TypeAlias = Annotated[
    XAmzTargetGetRdsDatabaseRecommendationProjectedMetrics | str,
    open_enum_validator(XAmzTargetGetRdsDatabaseRecommendationProjectedMetrics),
]
