from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetEcsServiceRecommendations(str, Enum):
    COMPUTE_OPTIMIZER_SERVICE_GET_ECS_SERVICE_RECOMMENDATIONS = "ComputeOptimizerService.GetECSServiceRecommendations"

    __str__ = str.__str__


XAmzTargetGetEcsServiceRecommendationsOrStr: TypeAlias = Annotated[
    XAmzTargetGetEcsServiceRecommendations | str, open_enum_validator(XAmzTargetGetEcsServiceRecommendations)
]
