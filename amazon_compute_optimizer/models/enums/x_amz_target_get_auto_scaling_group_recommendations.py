from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetAutoScalingGroupRecommendations(str, Enum):
    COMPUTE_OPTIMIZER_SERVICE_GET_AUTO_SCALING_GROUP_RECOMMENDATIONS = "ComputeOptimizerService.GetAutoScalingGroupRecommendations"

    __str__ = str.__str__


XAmzTargetGetAutoScalingGroupRecommendationsOrStr: TypeAlias = Annotated[
    XAmzTargetGetAutoScalingGroupRecommendations | str,
    open_enum_validator(XAmzTargetGetAutoScalingGroupRecommendations),
]
