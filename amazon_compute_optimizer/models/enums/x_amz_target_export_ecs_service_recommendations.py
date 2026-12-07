from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetExportEcsServiceRecommendations(str, Enum):
    COMPUTE_OPTIMIZER_SERVICE_EXPORT_ECS_SERVICE_RECOMMENDATIONS = "ComputeOptimizerService.ExportECSServiceRecommendations"

    __str__ = str.__str__


XAmzTargetExportEcsServiceRecommendationsOrStr: TypeAlias = Annotated[
    XAmzTargetExportEcsServiceRecommendations | str, open_enum_validator(XAmzTargetExportEcsServiceRecommendations)
]
