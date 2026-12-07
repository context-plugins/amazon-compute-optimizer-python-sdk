from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetEc2RecommendationProjectedMetrics(str, Enum):
    COMPUTE_OPTIMIZER_SERVICE_GET_EC2_RECOMMENDATION_PROJECTED_METRICS = "ComputeOptimizerService.GetEC2RecommendationProjectedMetrics"

    __str__ = str.__str__


XAmzTargetGetEc2RecommendationProjectedMetricsOrStr: TypeAlias = Annotated[
    XAmzTargetGetEc2RecommendationProjectedMetrics | str,
    open_enum_validator(XAmzTargetGetEc2RecommendationProjectedMetrics),
]
