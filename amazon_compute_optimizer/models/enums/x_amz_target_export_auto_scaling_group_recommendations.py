from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetExportAutoScalingGroupRecommendations(str, Enum):
    COMPUTE_OPTIMIZER_SERVICE_EXPORT_AUTO_SCALING_GROUP_RECOMMENDATIONS = "ComputeOptimizerService.ExportAutoScalingGroupRecommendations"

    __str__ = str.__str__


XAmzTargetExportAutoScalingGroupRecommendationsOrStr: TypeAlias = Annotated[
    XAmzTargetExportAutoScalingGroupRecommendations | str,
    open_enum_validator(XAmzTargetExportAutoScalingGroupRecommendations),
]
