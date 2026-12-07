from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetEcsServiceRecommendationProjectedMetrics(str, Enum):
    COMPUTE_OPTIMIZER_SERVICE_GET_ECS_SERVICE_RECOMMENDATION_PROJECTED_METRICS = "ComputeOptimizerService.GetECSServiceRecommendationProjectedMetrics"

    __str__ = str.__str__


XAmzTargetGetEcsServiceRecommendationProjectedMetricsOrStr: TypeAlias = Annotated[
    XAmzTargetGetEcsServiceRecommendationProjectedMetrics | str,
    open_enum_validator(XAmzTargetGetEcsServiceRecommendationProjectedMetrics),
]
